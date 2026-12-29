#!/usr/bin/env python3
"""Deterministic production readiness auditor for Flutter repositories.

Checks four pillars:
  1. UX & Feature Completeness (auto-update, dark mode, dynamic font scaling,
     localization, offline resilience, global error handling)
  2. OWASP MASVS v2.1.0 Static Security Patterns
  3. Performance, Memory Hygiene, and App Size Optimization
  4. Workflow Consistency & Optional CLI Scanners

Usage:
  python3 scripts/audit_flutter_app.py /path/to/app [--run-cli] [--strict] [--format json|text]
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable

GENERATED_SUFFIXES = (".g.dart", ".freezed.dart", ".mapper.dart", ".gr.dart", ".pb.dart")
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff"}
LARGE_IMAGE_BYTES = 200 * 1024  # 200 KB threshold for raster asset warning


@dataclass
class Finding:
    id: str
    pillar: str  # ux | security | optimization | consistency
    severity: str  # CRITICAL | HIGH | MEDIUM | LOW | INFO
    status: str  # PASS | FAIL | WARN | SKIPPED
    title: str
    detail: str
    locations: list[str] = field(default_factory=list)
    reference: str = ""


def iter_dart_files(app_root: Path, include_test: bool = False) -> list[Path]:
    dirs = [app_root / "lib"]
    if include_test and (app_root / "test").is_dir():
        dirs.append(app_root / "test")
    results: list[Path] = []
    for base in dirs:
        if not base.is_dir():
            continue
        for p in base.rglob("*.dart"):
            if any(p.name.endswith(sfx) for sfx in GENERATED_SUFFIXES):
                continue
            results.append(p)
    return sorted(results)


def read_text_safe(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def grep_files(
    files: Iterable[Path],
    pattern: re.Pattern[str],
    app_root: Path,
    limit: int = 25,
) -> list[str]:
    hits: list[str] = []
    for path in files:
        text = read_text_safe(path)
        for idx, line in enumerate(text.splitlines(), start=1):
            if pattern.search(line):
                rel = path.relative_to(app_root).as_posix()
                hits.append(f"{rel}:{idx}: {line.strip()[:120]}")
                if len(hits) >= limit:
                    return hits
    return hits


def has_dep(pubspec_text: str, pkg: str) -> bool:
    return re.search(rf"(?m)^\s*{re.escape(pkg)}\s*:", pubspec_text) is not None


def check_ux_features(app_root: Path, pubspec: str, dart_files: list[Path]) -> list[Finding]:
    findings: list[Finding] = []
    all_dart = "\n".join(read_text_safe(f) for f in dart_files)

    # 1. Auto-update / In-app update
    has_shorebird_cfg = (app_root / "shorebird.yaml").is_file()
    update_pkgs = [
        p
        for p in (
            "shorebird_code_push",
            "shorebird_updater",
            "in_app_update",
            "in_app_update_flutter",
            "upgrader",
            "firebase_remote_config",
        )
        if has_dep(pubspec, p)
    ]
    if has_shorebird_cfg or update_pkgs:
        detected = ([] if not has_shorebird_cfg else ["shorebird.yaml"]) + update_pkgs
        findings.append(
            Finding(
                id="UX-UPDATE-01",
                pillar="ux",
                severity="INFO",
                status="PASS",
                title="App update mechanism configured",
                detail=f"Detected update tooling: {', '.join(detected)}. Verify both OTA/store flows and non-blocking startup.",
                reference="references/ux-and-consistency.md",
            )
        )
        blocking_hits = grep_files(
            dart_files,
            re.compile(r"await\s+.*checkForUpdate\s*\("),
            app_root,
        )
        if blocking_hits:
            findings.append(
                Finding(
                    id="UX-UPDATE-02",
                    pillar="ux",
                    severity="MEDIUM",
                    status="WARN",
                    title="Potential startup-blocking update check",
                    detail="checkForUpdate() is awaited directly; ensure it does not block splash screen or initState.",
                    locations=blocking_hits,
                    reference="references/ux-and-consistency.md",
                )
            )
    else:
        findings.append(
            Finding(
                id="UX-UPDATE-01",
                pillar="ux",
                severity="HIGH",
                status="FAIL",
                title="No auto-update or in-app update mechanism detected",
                detail="Found neither shorebird.yaml nor any update package (shorebird_code_push, in_app_update, in_app_update_flutter, upgrader).",
                reference="references/ux-and-consistency.md",
            )
        )

    # 2. Dark mode & ThemeExtension
    has_dark_theme = "darkTheme:" in all_dart
    has_theme_mode = "themeMode:" in all_dart
    has_theme_ext = "extends ThemeExtension" in all_dart
    if has_dark_theme and has_theme_mode:
        findings.append(
            Finding(
                id="UX-THEME-01",
                pillar="ux",
                severity="INFO",
                status="PASS",
                title="Dark mode and ThemeMode configured",
                detail=f"darkTheme and themeMode detected. ThemeExtension in use: {has_theme_ext}.",
                reference="references/ux-and-consistency.md",
            )
        )
    else:
        missing = [k for k, ok in (("darkTheme", has_dark_theme), ("themeMode", has_theme_mode)) if not ok]
        findings.append(
            Finding(
                id="UX-THEME-01",
                pillar="ux",
                severity="HIGH",
                status="FAIL",
                title="Incomplete dark mode support",
                detail=f"Missing {', '.join(missing)} on MaterialApp/CupertinoApp. Default to ThemeMode.system with persisted user override.",
                reference="references/ux-and-consistency.md",
            )
        )

    non_theme_files = [
        f
        for f in dart_files
        if not any(tok in f.as_posix().lower() for tok in ("theme", "color", "palette", "token", "style"))
    ]
    hardcoded_color_hits = grep_files(
        non_theme_files,
        re.compile(r"\bColors\.(white|black|grey|gray|red|blue|green)\b|\bColor\(\s*0x[0-9A-Fa-f]{8}\s*\)"),
        app_root,
        limit=20,
    )
    if len(hardcoded_color_hits) >= 5:
        findings.append(
            Finding(
                id="UX-THEME-02",
                pillar="ux",
                severity="MEDIUM",
                status="WARN",
                title="Hardcoded colors detected outside theme files",
                detail=f"Found {len(hardcoded_color_hits)}+ hardcoded Colors.*/Color(0x...) usages in UI files; these frequently break Dark Mode contrast.",
                locations=hardcoded_color_hits[:10],
                reference="references/ux-and-consistency.md",
            )
        )

    # 3. Dynamic Font Size / TextScaler
    deprecated_tsf = grep_files(dart_files, re.compile(r"\btextScaleFactor\b"), app_root)
    if deprecated_tsf:
        findings.append(
            Finding(
                id="UX-FONT-01",
                pillar="ux",
                severity="MEDIUM",
                status="FAIL",
                title="Deprecated textScaleFactor API in use",
                detail="Migrate to TextScaler and MediaQuery.textScalerOf(context) to support Android 14+ nonlinear font scaling.",
                locations=deprecated_tsf,
                reference="references/ux-and-consistency.md",
            )
        )

    global_no_scaling = grep_files(
        dart_files,
        re.compile(r"MediaQuery\.withNoTextScaling|copyWith\s*\([^)]*textScaler\s*:\s*(const\s+)?TextScaler\.(noScaling|linear\(\s*1(\.0)?\s*\))"),
        app_root,
    )
    local_no_scaling = grep_files(
        dart_files,
        re.compile(r"TextScaler\.noScaling|TextScaler\.linear\(\s*1(\.0)?\s*\)"),
        app_root,
    )
    if global_no_scaling:
        findings.append(
            Finding(
                id="UX-FONT-02",
                pillar="ux",
                severity="HIGH",
                status="FAIL",
                title="Global system font scaling lock detected",
                detail="Disabling OS text scaling globally breaks accessibility. Allow user scaling and clamp safely only on dense subtrees.",
                locations=global_no_scaling,
                reference="references/ux-and-consistency.md",
            )
        )
    elif local_no_scaling:
        findings.append(
            Finding(
                id="UX-FONT-02",
                pillar="ux",
                severity="MEDIUM",
                status="WARN",
                title="Explicit TextScaler.noScaling or linear(1.0) overrides found",
                detail="Verify these are isolated single-widget overrides (e.g., dense chrome/badges) and not applied globally in MaterialApp.builder.",
                locations=local_no_scaling[:10],
                reference="references/ux-and-consistency.md",
            )
        )
    else:
        uses_text_scaler = bool(
            re.search(r"textScalerOf|withClampedTextScaling|textScaler\s*:", all_dart)
        )
        findings.append(
            Finding(
                id="UX-FONT-02",
                pillar="ux",
                severity="INFO",
                status="PASS" if uses_text_scaler else "WARN",
                title="Dynamic font scaling check",
                detail=(
                    "No scaling lock detected and explicit TextScaler / clamping APIs are present."
                    if uses_text_scaler
                    else "No scaling lock detected, but no explicit in-app font scale controller or safe TextScaler clamping found. Verify layouts at 1.5x–2.0x scale."
                ),
                reference="references/ux-and-consistency.md",
            )
        )

    # 4. Global Error Handling (3 Error Doors)
    has_flutter_err = "FlutterError.onError" in all_dart
    has_platform_err = "PlatformDispatcher.instance.onError" in all_dart or "platformDispatcher.onError" in all_dart
    has_err_widget = "ErrorWidget.builder" in all_dart
    if has_flutter_err and has_platform_err and has_err_widget:
        findings.append(
            Finding(
                id="UX-ERR-01",
                pillar="ux",
                severity="INFO",
                status="PASS",
                title="All three Flutter global error handlers configured",
                detail="Found FlutterError.onError, PlatformDispatcher onError, and custom ErrorWidget.builder.",
                reference="references/ux-and-consistency.md",
            )
        )
    else:
        missing_err = [
            name
            for name, ok in (
                ("FlutterError.onError", has_flutter_err),
                ("PlatformDispatcher.instance.onError", has_platform_err),
                ("ErrorWidget.builder", has_err_widget),
            )
            if not ok
        ]
        findings.append(
            Finding(
                id="UX-ERR-01",
                pillar="ux",
                severity="HIGH",
                status="FAIL",
                title="Missing global error handlers",
                detail=f"Missing {', '.join(missing_err)}. Uncaught async plugin errors or release-mode grey boxes will go unreported.",
                reference="references/ux-and-consistency.md",
            )
        )

    # 5. Localization & Synthetic flutter_gen deprecation
    has_l10n_yaml = (app_root / "l10n.yaml").is_file()
    has_flutter_l10n = has_dep(pubspec, "flutter_localizations")
    has_generate_true = re.search(r"(?m)^\s*generate\s*:\s*true\b", pubspec) is not None
    legacy_flutter_gen = grep_files(dart_files, re.compile(r"package:flutter_gen/"), app_root)
    if legacy_flutter_gen:
        findings.append(
            Finding(
                id="UX-L10N-01",
                pillar="ux",
                severity="HIGH",
                status="FAIL",
                title="Deprecated synthetic package:flutter_gen import detected",
                detail="Flutter 3.32 deprecated synthetic flutter_gen for removal. Generate l10n into lib/ with synthetic-package: false and import directly.",
                locations=legacy_flutter_gen,
                reference="references/ux-and-consistency.md",
            )
        )
    elif has_l10n_yaml and has_flutter_l10n and has_generate_true:
        findings.append(
            Finding(
                id="UX-L10N-01",
                pillar="ux",
                severity="INFO",
                status="PASS",
                title="Official Flutter localization pipeline configured",
                detail="l10n.yaml, flutter_localizations, and flutter: generate: true are configured.",
                reference="references/ux-and-consistency.md",
            )
        )
    else:
        findings.append(
            Finding(
                id="UX-L10N-01",
                pillar="ux",
                severity="LOW",
                status="WARN",
                title="Localization scaffolding incomplete or absent",
                detail="Missing one or more of l10n.yaml, flutter_localizations, or flutter: generate: true.",
                reference="references/ux-and-consistency.md",
            )
        )

    # 6. Offline / Connectivity reachability
    has_conn_plus = has_dep(pubspec, "connectivity_plus")
    has_real_checker = has_dep(pubspec, "internet_connection_checker_plus") or has_dep(
        pubspec, "internet_connection_checker"
    )
    if has_conn_plus and not has_real_checker:
        findings.append(
            Finding(
                id="UX-OFFLINE-01",
                pillar="ux",
                severity="LOW",
                status="WARN",
                title="connectivity_plus used without reachability verification",
                detail="connectivity_plus detects Wi-Fi/cellular state only, not actual internet access. Pair with internet_connection_checker_plus or SocketException handling.",
                reference="references/ux-and-consistency.md",
            )
        )

    return findings


def check_security(app_root: Path, pubspec: str, dart_files: list[Path]) -> list[Finding]:
    findings: list[Finding] = []

    # 1. Bundled .env / flutter_dotenv (MASVS-CRYPTO-2 / CWE-798)
    dotenv_hits = grep_files(dart_files, re.compile(r"\bdotenv\b|flutter_dotenv"), app_root)
    env_in_pubspec = re.search(r"(?m)^\s*-\s*.*\.env\b", pubspec) is not None
    if dotenv_hits or env_in_pubspec or has_dep(pubspec, "flutter_dotenv"):
        findings.append(
            Finding(
                id="SEC-01",
                pillar="security",
                severity="CRITICAL",
                status="FAIL",
                title="Bundled .env or flutter_dotenv detected (MASVS-CRYPTO-2 / CWE-798)",
                detail="Bundled .env assets are shipped in plaintext inside APK/IPA flutter_assets. Move true secrets to a backend proxy.",
                locations=dotenv_hits,
                reference="references/security-masvs.md",
            )
        )

    # 2. Hardcoded secret-looking literals
    secret_hits = grep_files(
        dart_files,
        re.compile(
            r"(?i)(api[_-]?key|secret[_-]?key|private[_-]?key|client[_-]?secret|bearer\s+[a-z0-9\-_.]{12,}|sk-[a-zA-Z0-9]{20,}|AKIA[0-9A-Z]{16})\s*[:=]\s*['\"][^'\"]{8,}['\"]"
        ),
        app_root,
    )
    if secret_hits:
        findings.append(
            Finding(
                id="SEC-02",
                pillar="security",
                severity="CRITICAL",
                status="FAIL",
                title="Potential hardcoded credentials in Dart source (MASVS-CRYPTO-2 / CWE-798)",
                detail="High-risk secret pattern found in lib/. Revoke leaked keys and serve privileged credentials from backend APIs.",
                locations=secret_hits,
                reference="references/security-masvs.md",
            )
        )

    # 3. Tokens stored in SharedPreferences (MASVS-STORAGE-1 / CWE-312)
    sp_token_hits = grep_files(
        dart_files,
        re.compile(r"(?i)(SharedPreferences|prefs\.(set|get)String).*(token|jwt|auth|secret|password|session|cookie)"),
        app_root,
    )
    if sp_token_hits:
        findings.append(
            Finding(
                id="SEC-03",
                pillar="security",
                severity="CRITICAL",
                status="FAIL",
                title="Sensitive credentials likely stored in SharedPreferences (MASVS-STORAGE-1 / CWE-312)",
                detail="SharedPreferences is unencrypted plaintext. Migrate tokens/PII to flutter_secure_storage.",
                locations=sp_token_hits,
                reference="references/security-masvs.md",
            )
        )
    elif not has_dep(pubspec, "flutter_secure_storage"):
        findings.append(
            Finding(
                id="SEC-03B",
                pillar="security",
                severity="MEDIUM",
                status="WARN",
                title="flutter_secure_storage not present in pubspec.yaml",
                detail="If the app handles auth tokens or sensitive user data, add flutter_secure_storage (Keychain / Keystore).",
                reference="references/security-masvs.md",
            )
        )

    # 4. Unguarded print/debugPrint (MASVS-STORAGE-2 / CWE-532)
    print_hits = grep_files(dart_files, re.compile(r"\b(print|debugPrint)\s*\("), app_root, limit=20)
    if print_hits:
        findings.append(
            Finding(
                id="SEC-04",
                pillar="security",
                severity="MEDIUM",
                status="WARN",
                title="print() or debugPrint() statements found (MASVS-STORAGE-2 / CWE-532)",
                detail=f"Found {len(print_hits)}+ logging calls. Guard logs behind kDebugMode and ensure auth headers/bodies are never logged.",
                locations=print_hits[:10],
                reference="references/security-masvs.md",
            )
        )

    # 5. badCertificateCallback (MASVS-NETWORK-1 / CWE-295)
    tls_bypass = grep_files(dart_files, re.compile(r"\bbadCertificateCallback\b"), app_root)
    if tls_bypass:
        findings.append(
            Finding(
                id="SEC-05",
                pillar="security",
                severity="CRITICAL",
                status="FAIL",
                title="TLS certificate validation override detected (MASVS-NETWORK-1 / CWE-295)",
                detail="badCertificateCallback disables TLS verification in Dart. Remove it before release.",
                locations=tls_bypass,
                reference="references/security-masvs.md",
            )
        )

    # 6. Cleartext traffic & Android scaffolding (MASVS-NETWORK-1 / MASVS-PLATFORM-1)
    platform_files = [
        p
        for sub in ("android", "ios")
        if (app_root / sub).is_dir()
        for p in (app_root / sub).rglob("*")
        if p.name in ("AndroidManifest.xml", "Info.plist", "network_security_config.xml")
        and "build" not in p.parts
    ]
    cleartext_hits = grep_files(
        platform_files,
        re.compile(r'usesCleartextTraffic\s*=\s*"true"|NSAllowsArbitraryLoads|cleartextTrafficPermitted\s*=\s*"true"'),
        app_root,
    )
    if cleartext_hits:
        findings.append(
            Finding(
                id="SEC-06",
                pillar="security",
                severity="CRITICAL",
                status="FAIL",
                title="Cleartext HTTP traffic allowed in platform config (MASVS-NETWORK-1 / CWE-319)",
                detail="Disable usesCleartextTraffic and NSAllowsArbitraryLoads for production builds.",
                locations=cleartext_hits,
                reference="references/security-masvs.md",
            )
        )

    main_manifest = app_root / "android/app/src/main/AndroidManifest.xml"
    if main_manifest.is_file():
        m_text = read_text_safe(main_manifest)
        if 'android:allowBackup="false"' not in m_text:
            has_rules = "android:dataExtractionRules" in m_text
            findings.append(
                Finding(
                    id="SEC-07",
                    pillar="security",
                    severity="MEDIUM" if has_rules else "HIGH",
                    status="WARN" if has_rules else "FAIL",
                    title="Android allowBackup is not explicitly disabled (MASVS-STORAGE-1 / CWE-926)",
                    detail=(
                        'dataExtractionRules found, but android:allowBackup="false" is not set; verify sensitive keys/files are excluded from backups.'
                        if has_rules
                        else 'Android defaults android:allowBackup to "true", which can expose app data or trigger Keystore unwrap errors on restore. Set android:allowBackup="false" or explicit dataExtractionRules.'
                    ),
                    locations=[main_manifest.relative_to(app_root).as_posix()],
                    reference="references/security-masvs.md",
                )
            )
        exported_hits = grep_files([main_manifest], re.compile(r'android:exported\s*=\s*"true"'), app_root)
        if len(exported_hits) > 1:
            findings.append(
                Finding(
                    id="SEC-08",
                    pillar="security",
                    severity="MEDIUM",
                    status="WARN",
                    title="Multiple exported Android components (MASVS-PLATFORM-1 / CWE-926)",
                    detail="Review every exported='true' component in AndroidManifest.xml (and merged manifest) to confirm only launcher/deep-link entrypoints are exposed.",
                    locations=exported_hits,
                    reference="references/security-masvs.md",
                )
            )

    # 7. WebView JS Channels & Deep Links (MASVS-PLATFORM-1/2)
    js_channel_hits = grep_files(dart_files, re.compile(r"\baddJavaScriptChannel\b"), app_root)
    if js_channel_hits:
        findings.append(
            Finding(
                id="SEC-09",
                pillar="security",
                severity="HIGH",
                status="WARN",
                title="WebView JavaScript channel exposed (MASVS-PLATFORM-2 / CWE-749)",
                detail="Verify NavigationDelegate enforces a strict HTTPS host allowlist and never exposes tokens or privileged actions to JS.",
                locations=js_channel_hits,
                reference="references/security-masvs.md",
            )
        )

    deeplink_param_hits = grep_files(
        dart_files,
        re.compile(r"state\.uri\.queryParameters|uri\.queryParameters"),
        app_root,
    )
    if deeplink_param_hits:
        findings.append(
            Finding(
                id="SEC-10",
                pillar="security",
                severity="MEDIUM",
                status="WARN",
                title="Deep-link query parameters consumed (MASVS-PLATFORM-1 / CWE-939)",
                detail="Audit every route consuming incoming URI parameters to ensure strict allowlist validation and re-authorization.",
                locations=deeplink_param_hits[:10],
                reference="references/security-masvs.md",
            )
        )

    # 8. Biometric auth boolean-gate warning (MASVS-AUTH-2)
    if has_dep(pubspec, "local_auth"):
        local_auth_hits = grep_files(dart_files, re.compile(r"\bauthenticate\s*\("), app_root)
        findings.append(
            Finding(
                id="SEC-11",
                pillar="security",
                severity="MEDIUM",
                status="WARN",
                title="local_auth detected — verify cryptographic binding (MASVS-AUTH-2)",
                detail="A boolean check on local_auth can be bypassed via Frida on rooted/jailbroken devices. Bind biometrics to Keychain/Keystore keys for sensitive operations.",
                locations=local_auth_hits,
                reference="references/security-masvs.md",
            )
        )

    return findings


def check_optimization(app_root: Path, dart_files: list[Path]) -> list[Finding]:
    findings: list[Finding] = []

    # 1. Impeller accidentally disabled
    platform_cfg = [
        app_root / "android/app/src/main/AndroidManifest.xml",
        app_root / "ios/Runner/Info.plist",
    ]
    impeller_off = grep_files(
        [p for p in platform_cfg if p.is_file()],
        re.compile(r"EnableImpeller.*false|FLTEnableImpeller", re.IGNORECASE),
        app_root,
    )
    if impeller_off:
        findings.append(
            Finding(
                id="OPT-RENDER-01",
                pillar="optimization",
                severity="HIGH",
                status="WARN",
                title="Impeller override detected in platform configuration",
                detail="Impeller is the default renderer on iOS and Android API 29+. Remove legacy opt-out flags unless tracking a documented engine bug.",
                locations=impeller_off,
                reference="references/optimization-playbook.md",
            )
        )

    # 2. shrinkWrap: true in ScrollViews
    shrink_hits = grep_files(dart_files, re.compile(r"\bshrinkWrap\s*:\s*true\b"), app_root)
    if shrink_hits:
        findings.append(
            Finding(
                id="OPT-RENDER-02",
                pillar="optimization",
                severity="MEDIUM",
                status="WARN",
                title="shrinkWrap: true disables ListView/GridView virtualization",
                detail="Replace shrinkWrap: true on dynamic or long lists with CustomScrollView + SliverList/SliverGrid.",
                locations=shrink_hits[:10],
                reference="references/optimization-playbook.md",
            )
        )

    # 3. Expensive raster ops: Opacity widget, saveLayer, antiAliasWithSaveLayer
    raster_hits = grep_files(
        dart_files,
        re.compile(r"\bOpacity\s*\(|\bsaveLayer\s*\(|Clip\.antiAliasWithSaveLayer"),
        app_root,
    )
    if raster_hits:
        findings.append(
            Finding(
                id="OPT-RENDER-03",
                pillar="optimization",
                severity="MEDIUM",
                status="WARN",
                title="Potential GPU offscreen-buffer operations detected",
                detail="Opacity widgets (especially in animations), saveLayer(), and Clip.antiAliasWithSaveLayer can trigger expensive GPU render-target switches.",
                locations=raster_hits[:10],
                reference="references/optimization-playbook.md",
            )
        )

    # 4. Potential undisposed controllers / subscriptions / timers
    disposable_re = re.compile(
        r"\b(TextEditingController|AnimationController|ScrollController|FocusNode|PageController|TabController|StreamSubscription|Timer\.periodic)\b"
    )
    leak_suspects: list[str] = []
    for f in dart_files:
        txt = read_text_safe(f)
        if disposable_re.search(txt) and not re.search(r"\.(dispose|cancel)\s*\(", txt):
            leak_suspects.append(f.relative_to(app_root).as_posix())
    if leak_suspects:
        findings.append(
            Finding(
                id="OPT-MEM-01",
                pillar="optimization",
                severity="HIGH",
                status="WARN",
                title="Files instantiating disposables without visible dispose()/cancel()",
                detail="Inspect these files to confirm controllers, timers, or stream subscriptions are properly disposed or owned externally.",
                locations=leak_suspects[:15],
                reference="references/optimization-playbook.md",
            )
        )

    # 5. Network images without cacheWidth / memCacheWidth
    img_hits = grep_files(
        dart_files,
        re.compile(r"\b(Image\.network|CachedNetworkImage)\s*\("),
        app_root,
    )
    if img_hits:
        all_dart = "\n".join(read_text_safe(f) for f in dart_files)
        if not re.search(r"\b(cacheWidth|cacheHeight|memCacheWidth|memCacheHeight|ResizeImage)\b", all_dart):
            findings.append(
                Finding(
                    id="OPT-MEM-02",
                    pillar="optimization",
                    severity="MEDIUM",
                    status="WARN",
                    title="Network images loaded without decode-size bounds",
                    detail="Consider server/CDN resizing and cacheWidth/memCacheWidth to prevent oversized decoded bitmaps from exhausting Flutter's ~100 MB default ImageCache.",
                    locations=img_hits[:10],
                    reference="references/optimization-playbook.md",
                )
            )

    # 6. Large uncompressed raster assets (>200 KB PNG/JPG)
    large_assets: list[str] = []
    for p in app_root.rglob("*"):
        if any(part in ("build", ".dart_tool", "android", "ios", "macos", "windows", "linux") for part in p.parts):
            continue
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
            sz = p.stat().st_size
            if sz > LARGE_IMAGE_BYTES:
                large_assets.append(f"{p.relative_to(app_root).as_posix()} ({sz // 1024} KB)")
    if large_assets:
        findings.append(
            Finding(
                id="OPT-SIZE-01",
                pillar="optimization",
                severity="MEDIUM",
                status="WARN",
                title="Large raster image assets (>200 KB) bundled in repo",
                detail="Convert large PNG/JPEG assets to WebP or compress/resize them to cut download size and decode memory.",
                locations=large_assets[:15],
                reference="references/optimization-playbook.md",
            )
        )

    # 7. Android R8 / Shrinking checks
    for gradle_rel in ("android/app/build.gradle.kts", "android/app/build.gradle", "android/gradle.properties"):
        gp = app_root / gradle_rel
        if not gp.is_file():
            continue
        g_txt = read_text_safe(gp)
        if re.search(r"(isMinifyEnabled|minifyEnabled)\s*=?\s*false", g_txt):
            findings.append(
                Finding(
                    id="OPT-SIZE-02",
                    pillar="optimization",
                    severity="HIGH",
                    status="FAIL",
                    title="Android R8 minification explicitly disabled",
                    detail="Remove minifyEnabled/isMinifyEnabled = false in release buildType; keep R8 enabled with proguard-android-optimize.txt.",
                    locations=[gradle_rel],
                    reference="references/optimization-playbook.md",
                )
            )
        if "android.enableR8.fullMode=false" in g_txt:
            findings.append(
                Finding(
                    id="OPT-SIZE-03",
                    pillar="optimization",
                    severity="LOW",
                    status="WARN",
                    title="R8 Full Mode explicitly disabled in gradle.properties",
                    detail="Deleting android.enableR8.fullMode=false unlocks stronger bytecode shrinking and optimization.",
                    locations=[gradle_rel],
                    reference="references/optimization-playbook.md",
                )
            )

    return findings


def check_consistency(app_root: Path, pubspec: str) -> list[Finding]:
    findings: list[Finding] = []
    ao = app_root / "analysis_options.yaml"
    if not ao.is_file():
        findings.append(
            Finding(
                id="CON-LINT-01",
                pillar="consistency",
                severity="HIGH",
                status="FAIL",
                title="Missing analysis_options.yaml",
                detail="Add a shared analysis_options.yaml (e.g., very_good_analysis or team package) with strict-casts, strict-inference, and strict-raw-types.",
            )
        )
    else:
        ao_txt = read_text_safe(ao)
        missing_strict = [
            k for k in ("strict-casts", "strict-inference", "strict-raw-types") if k not in ao_txt
        ]
        if missing_strict:
            findings.append(
                Finding(
                    id="CON-LINT-02",
                    pillar="consistency",
                    severity="MEDIUM",
                    status="WARN",
                    title="Analyzer strict language modes not fully enabled",
                    detail=f"Consider enabling {', '.join(missing_strict)} under analyzer.language in analysis_options.yaml.",
                    locations=["analysis_options.yaml"],
                )
            )

    if not (app_root / "pubspec.lock").is_file():
        findings.append(
            Finding(
                id="CON-LOCK-01",
                pillar="consistency",
                severity="HIGH",
                status="FAIL",
                title="pubspec.lock missing — weak supply-chain evidence",
                detail="Commit pubspec.lock for Flutter application repos so exact resolved versions are audited and reproducible.",
            )
        )

    if not has_dep(pubspec, "leak_tracker_flutter_testing"):
        findings.append(
            Finding(
                id="CON-TEST-01",
                pillar="consistency",
                severity="LOW",
                status="WARN",
                title="Automated widget leak testing not configured",
                detail="Add leak_tracker_flutter_testing under dev_dependencies and enable it in test/flutter_test_config.dart.",
                reference="references/optimization-playbook.md",
            )
        )

    return findings


def run_cli_checks(app_root: Path) -> list[Finding]:
    findings: list[Finding] = []
    tools = [
        (
            "CLI-ANALYZE",
            "consistency",
            "flutter",
            ["flutter", "analyze", "--no-pub"],
            "Static analysis via flutter analyze",
            "HIGH",
        ),
        (
            "CLI-OSV",
            "security",
            "osv-scanner",
            ["osv-scanner", "scan", "source", "--lockfile=pubspec.lock"],
            "CVE scan via osv-scanner on pubspec.lock",
            "CRITICAL",
        ),
        (
            "CLI-GITLEAKS",
            "security",
            "gitleaks",
            ["gitleaks", "dir", ".", "--no-banner"],
            "Secrets scan via gitleaks",
            "CRITICAL",
        ),
        (
            "CLI-DEPVAL",
            "optimization",
            "dependency_validator",
            ["dart", "pub", "global", "run", "dependency_validator"],
            "Unused/misplaced dependency check via dependency_validator",
            "MEDIUM",
        ),
    ]

    for fid, pillar, binary, cmd, title, fail_sev in tools:
        exe = binary if binary != "dependency_validator" else "dart"
        if shutil.which(exe) is None:
            findings.append(
                Finding(
                    id=fid,
                    pillar=pillar,
                    severity="INFO",
                    status="SKIPPED",
                    title=title,
                    detail=f"Executable '{exe}' not found on PATH; check skipped.",
                )
            )
            continue
        if fid == "CLI-OSV" and not (app_root / "pubspec.lock").is_file():
            findings.append(
                Finding(
                    id=fid,
                    pillar=pillar,
                    severity="HIGH",
                    status="SKIPPED",
                    title=title,
                    detail="Skipped because pubspec.lock is missing.",
                )
            )
            continue
        try:
            proc = subprocess.run(
                cmd,
                cwd=app_root,
                capture_output=True,
                text=True,
                timeout=180,
            )
            combined = (proc.stdout + "\n" + proc.stderr).strip()
            if proc.returncode == 0:
                findings.append(
                    Finding(
                        id=fid,
                        pillar=pillar,
                        severity="INFO",
                        status="PASS",
                        title=title,
                        detail="Completed with zero reported issues.",
                    )
                )
            elif fid == "CLI-DEPVAL" and "No active package dependency_validator" in combined:
                findings.append(
                    Finding(
                        id=fid,
                        pillar=pillar,
                        severity="INFO",
                        status="SKIPPED",
                        title=title,
                        detail="Not activated globally; install with 'dart pub global activate dependency_validator'.",
                    )
                )
            else:
                snippet = combined.splitlines()[:8]
                extra = " (exit 128: no packages scanned)" if fid == "CLI-OSV" and proc.returncode == 128 else ""
                findings.append(
                    Finding(
                        id=fid,
                        pillar=pillar,
                        severity=fail_sev,
                        status="FAIL",
                        title=title,
                        detail=f"Exited with code {proc.returncode}{extra}.",
                        locations=snippet,
                    )
                )
        except subprocess.TimeoutExpired:
            findings.append(
                Finding(
                    id=fid,
                    pillar=pillar,
                    severity="MEDIUM",
                    status="SKIPPED",
                    title=title,
                    detail="Command timed out after 180 seconds.",
                )
            )

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a Flutter app repository.")
    parser.add_argument("app_path", type=Path, help="Path to the Flutter app root directory")
    parser.add_argument("--run-cli", action="store_true", help="Also run external CLI tools if installed")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any CRITICAL or HIGH FAIL is found")
    parser.add_argument("--format", choices=("json", "text"), default="json")
    args = parser.parse_args()

    app_root = args.app_path.resolve()
    pubspec_path = app_root / "pubspec.yaml"
    if not pubspec_path.is_file():
        print(f"Error: pubspec.yaml not found in {app_root}", file=sys.stderr)
        return 2

    pubspec = read_text_safe(pubspec_path)
    dart_files = iter_dart_files(app_root)

    all_findings: list[Finding] = []
    all_findings.extend(check_ux_features(app_root, pubspec, dart_files))
    all_findings.extend(check_security(app_root, pubspec, dart_files))
    all_findings.extend(check_optimization(app_root, dart_files))
    all_findings.extend(check_consistency(app_root, pubspec))
    if args.run_cli:
        all_findings.extend(run_cli_checks(app_root))

    summary = {
        "app_root": str(app_root),
        "dart_files_scanned": len(dart_files),
        "counts": {
            "PASS": sum(1 for f in all_findings if f.status == "PASS"),
            "FAIL": sum(1 for f in all_findings if f.status == "FAIL"),
            "WARN": sum(1 for f in all_findings if f.status == "WARN"),
            "SKIPPED": sum(1 for f in all_findings if f.status == "SKIPPED"),
        },
        "critical_or_high_failures": sum(
            1 for f in all_findings if f.status == "FAIL" and f.severity in ("CRITICAL", "HIGH")
        ),
        "findings": [asdict(f) for f in all_findings],
    }

    if args.format == "json":
        print(json.dumps(summary, indent=2))
    else:
        print(f"Flutter Audit: {app_root} ({len(dart_files)} Dart files)")
        print(f"Summary: {summary['counts']}")
        for f in all_findings:
            print(f"[{f.status}][{f.severity}][{f.id}] {f.title} — {f.detail}")
            for loc in f.locations[:5]:
                print(f"   -> {loc}")

    if args.strict and summary["critical_or_high_failures"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
