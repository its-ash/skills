#!/usr/bin/env python3
"""Deterministic MT5 Plugin static pre-scanner & MetaEditor64 CLI wrapper."""
import argparse
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

STATIC_RULES = [
    ("MT5-MEM-02", "CRITICAL", r"\b(iMA|iRSI|iATR|iMACD|iBands|iCustom)\s*\(",
     "Indicator handle creation detected; verify it runs ONLY in OnInit(), never in OnTick/OnCalculate."),
    ("MT5-MEM-03", "HIGH", r"\bArrayResize\s*\(\s*[^,]+,\s*[^,)]+\)",
     "ArrayResize called without 3rd reserve_size parameter; risk of repeated heap reallocations in loops."),
    ("MT5-MEM-04", "HIGH", r"\bsizeof\s*\([^)]+\)\s*/\s*sizeof\s*\(",
     "sizeof(arr)/sizeof(T) returns wrong count (52-byte wrapper) on dynamic arrays/params; use ArraySize()."),
    ("MT5-OPT-02", "HIGH", r"\bHistorySelect\s*\(\s*0\s*,",
     "Unbounded HistorySelect(0, ...) loads entire account history; bound time window tightly."),
    ("MT5-OPT-03", "HIGH", r"double\s+OnTester\s*\([\s\S]{0,400}?return\s+0(\.0+)?\s*;",
     "OnTester() returns 0; MT5 silently drops zero-scored passes from optimization reports."),
    ("MT5-DLL-01", "CRITICAL", r'#import\s+"[^"]+\.dll"',
     "C++ DLL import detected; audit x64 parity, explicit struct pack(N), offsetof(), and UTF-16 StringInit()."),
    ("MT5-SRV-01", "CRITICAL", r"MT5APIServer\.h|IMTServerPlugin",
     "Broker Server API plugin detected; audit x64 static CRT (/MT), non-blocking hooks, thread locks, and Release()."),
]


def scan_file(path: Path) -> list[tuple[str, str, str, int, str]]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    findings = []
    for rule_id, sev, pattern, msg in STATIC_RULES:
        for m in re.finditer(pattern, text, flags=re.MULTILINE):
            line_no = text.count("\n", 0, m.start()) + 1
            findings.append((sev, rule_id, str(path), line_no, msg))
    if path.suffix.lower() in {".mq5", ".mqh"}:
        news = len(re.findall(r"\bnew\s+[A-Za-z_]", text))
        deletes = len(re.findall(r"\bdelete\b", text))
        if news > 0 and deletes == 0:
            findings.append(("CRITICAL", "MT5-MEM-01", str(path), 1,
                             f"Found {news} 'new' allocations with 0 'delete' statements in file."))
        if "OnCalculate" in text and "prev_calculated" not in text:
            findings.append(("CRITICAL", "MT5-OPT-01", str(path), 1,
                             "OnCalculate present without prev_calculated incremental guard."))
    return findings


def compile_mql5(metaeditor: str, source: Path, inc_dir: str | None, syntax_only: bool) -> int:
    if source.suffix.lower() == ".mqh":
        print("ERROR: Do not compile standalone .mqh headers; pass the owning .mq5 entry point.", file=sys.stderr)
        return 2
    if not source.exists():
        print(f"ERROR: Source file not found: {source}", file=sys.stderr)
        return 2
    ex5_path = source.with_suffix(".ex5")
    before_mtime = ex5_path.stat().st_mtime if ex5_path.exists() else 0.0
    with tempfile.NamedTemporaryFile(suffix=".log", delete=False) as tf:
        log_path = Path(tf.name)
    cmd = [metaeditor, f"/compile:{source}", f"/log:{log_path}"]
    if inc_dir:
        cmd.append(f"/inc:{inc_dir}")
    if syntax_only:
        cmd.append("/s")
    # MetaEditor64 exits 1 even on success; ignore returncode and parse UTF-16LE log.
    try:
        subprocess.run(cmd, check=False)
    except OSError as exc:
        log_path.unlink(missing_ok=True)
        print(f"ERROR: Failed to invoke MetaEditor ({metaeditor}): {exc}", file=sys.stderr)
        return 2
    time.sleep(0.2)
    raw = log_path.read_bytes() if log_path.exists() else b""
    log_path.unlink(missing_ok=True)
    log_text = (
        raw.decode("utf-16-le", errors="ignore")
        if raw.startswith(b"\xff\xfe") or b"\x00" in raw
        else raw.decode("utf-8", errors="ignore")
    )
    print(log_text.strip())
    ok_result = bool(re.search(r"Result:\s+0\s+errors", log_text))
    fresh_bin = syntax_only or (ex5_path.exists() and ex5_path.stat().st_mtime > before_mtime)
    if ok_result and fresh_bin:
        print("\n[VERIFIED] Clean compile (0 errors).")
        return 0
    print("\n[FAILED] Compilation errors detected or .ex5 not refreshed.", file=sys.stderr)
    return 1


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sc = sub.add_parser("scan")
    sc.add_argument("target")
    cp = sub.add_parser("compile")
    cp.add_argument("source")
    cp.add_argument("--metaeditor", default=os.environ.get("MT5_METAEDITOR", r"C:\Program Files\MetaTrader 5\metaeditor64.exe"))
    cp.add_argument("--inc", default=os.environ.get("MT5_INC"))
    cp.add_argument("--syntax-only", action="store_true")
    args = ap.parse_args()

    if args.cmd == "scan":
        target = Path(args.target)
        if not target.exists():
            print(f"ERROR: Target not found: {target}", file=sys.stderr)
            return 2
        files = [target] if target.is_file() else [
            p for p in target.rglob("*") if p.suffix.lower() in {".mq5", ".mqh", ".cpp", ".h", ".hpp"}
        ]
        all_findings = []
        for f in files:
            all_findings.extend(scan_file(f))
        if not all_findings:
            print("No static pre-scan warnings triggered.")
            return 0
        for sev, rid, fpath, line, msg in all_findings:
            print(f"[{sev}] {rid} {fpath}:{line} — {msg}")
        return 1 if any(x[0] == "CRITICAL" for x in all_findings) else 0

    return compile_mql5(args.metaeditor, Path(args.source), args.inc, args.syntax_only)


if __name__ == "__main__":
    sys.exit(main())
