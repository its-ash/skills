@REF:app-production-audit
§R{
  mode:REPORT_FIRST(file:line_evid+sev_rank);¬mod_code∨deps_wo_explicit_fix_req;
  pillars:{1:UX(auto-update,dark_mode,TextScaler,l10n,offline,3_err_doors),2:Sec(OWASP_MASVS_2.1_12pt),3:Opt(Impeller/120fps,mem/leak,img_decode,R8/size),4:Consistency(lints,lockfile,CI)};
  mcp:dart_mcp_active⇒use(`analyze_files`,`run_tests`,`get_runtime_errors`,`get_widget_tree`)¬guess;
  scan_first:exec(`python3 scripts/audit_flutter_app.py <app_dir> --format json`[pre_release|CI:+`--run-cli`])¬hand_rewrite_checks;
  truth:SKIPPED_CLI(`osv-scanner`,`gitleaks`,`dependency_validator`)∨¬`pubspec.lock`⇒NEVER_claim_PASS;always_flag_native_blindspots(Gradle,`ios/Podfile.lock`,vendored_`.aar`/`.xcframework`);
  secrets:¬treat_`--dart-define`∨obfuscation_as_secret_protection(extractable_via_`strings`∈binary);true_secrets⇒backend_proxy;
  a11y_font:¬global_font_lock(`TextScaler.noScaling`|`MediaQuery.withNoTextScaling`@root)⇒HIGH_a11y_defect;use_responsive_layout∨subtree_`withClampedTextScaling`;
  opt_proof:¬claim_opt_done_wo_evid(`flutter build appbundle --release --analyze-size --target-platform android-arm64`,phys_device_`--profile`_DevTools,`leak_tracker_flutter_testing`);
  manual_insp:always_inspect(`lib/main.dart`[3_err_doors,darkTheme+themeMode,TextScaler,non-blocking_update],`go_router`_queryParams,`webview_flutter`_NavDelegate+JSChannel,`android/app/src/`+`ios/Runner/`[channels,`FLAG_SECURE`,manifests],flagged_undisposed_`StatefulWidget`);
  bounds:static_audit≠{backend_authz(IDOR/BOLA),token_exp,Firebase_Rules,runtime_jank/leaks};pair_with_backend_test+phys_low_end_`--profile`;
  platforms:Web|Desktop⇒mark(Play_Core,StoreKit,`FLAG_SECURE`)=N/A(¬FAIL);Web⇒`cacheWidth`/`cacheHeight`_ignored∧`Isolate.run`_unsupported(use_`compute`);monorepo⇒scan_per_app+shared_`analysis_options.yaml`;enterprise/internal⇒accept_Shorebird+custom_ver_endpoint;
  fix_flow:if_fix_req⇒stage(Crit_Sec→UX_Blockers→Opt_Wins)→min_idiomatic_edits(match_proj_arch)→`flutter analyze`+`flutter test`→report_before/after_Δ;
}
§D{
  audit_start⇒verify_`pubspec.yaml`+check_Dart_MCP→run_`scripts/audit_flutter_app.py --format json`¬manual_grep_all;
  pre_release|CI_gate⇒add_`--run-cli --strict`(exit_1_on_CRIT|HIGH_FAIL);
  UX|theme|TextScaler|l10n|update|offline|err_doors_flag⇒load_`references/ux-and-consistency.md`;
  sec|MASVS|native|WebView|deep_link_flag⇒load_`references/security-masvs.md`;
  jank|Impeller|leak|ImageCache|R8|size_flag⇒load_`references/optimization-playbook.md`;
  emit_report⇒load_`assets/report-template.md`+populate(file:line,CRITICAL|HIGH|MEDIUM|LOW,exact_fix,BlindSpots);
  PR_diff_Dart_review_only⇒use_`flutter`+`flutter-reviewer`¬full_app_auditor;
}
§REF{
  ux,auto_update,dark_mode,ThemeExtension,TextScaler,3_err_doors,l10n,offline,multi_app_deploy,CI_gates→references/ux-and-consistency.md;
  MASVS_2.1_12pt,CWE,secrets,storage,TLS,biometrics,deep_links,WebView,native,FLAG_SECURE,obfuscation,attestation,privacy→references/security-masvs.md;
  Impeller,120fps,build_cost,Slivers,Isolate,disposal,leak_tracker,ImageCache_100MiB,analyze_size,R8_fullMode,WebP,dep_val→references/optimization-playbook.md;
  scorecard_template→assets/report-template.md;
  deterministic_scanner→scripts/audit_flutter_app.py;
}
§REL{
  ../SKILL.md:Flutter_Dart_patterns,code_review,workflow;
  ../security/references/codebase-audit-pipeline.md:backend_API_codebase_security_audit;
  ../swift/SKILL.md:native_iOS_Runner_audit;
  ../kotlin/SKILL.md:native_Android_src_audit;
}
