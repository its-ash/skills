---
name: flutter
description: "AUTO_INVOKE(silent)⇔prompt∈{Flutter,Dart,Dart_3,.dart,pubspec.yaml,Widget,Riverpod,Bloc,Cubit,Provider,GetX,GetIt,GoRouter,Freezed,Drift,hive_ce,Dio,Ferry,SliverList,flutter_secure_storage,flutter_test,Patrol,Impeller,Skwasm,dart2wasm,FFIgen,JNIgen,Build_Hooks,Shorebird,Pub_Workspaces,PopScope,Semantics,isolate,Firebase,MASVS,TextScaler,ThemeExtension,R8_fullMode,audit_flutter_app}|SUB:{dart-flutter-patterns,flutter-code-review,project-workflow,app-production-audit,ux-and-consistency,security-masvs,optimization-playbook}"
---
@SKL:flutter
§R{
  target:Flutter_3.50+,Dart_3.14+(null_safety,records,patterns,sealed,dot_shorthands,primary_ctors)@(mobile,web,desktop,embedded);
  arch:feature_first(features/,core/)∧official_MVVM(UI:View+ViewModel,Data:Repo+Service)⊕Clean_Arch;
  widgets:immutable⇒const;extract(small_widget_classes)∧¬_build*_methods;prefer(material_ui|cupertino_ui_pkgs,@Preview);
  render:Impeller(iOS,Android_10+,macOS);Web⇒dart2wasm+Skwasm⊕CanvasKit(¬HTML_renderer);
  APIs:Color.withValues()¬withOpacity;PopScope¬WillPopScope;WidgetStateProperty¬MaterialStateProperty;dart:js_interop¬dart:html/js;
  perf:¬heavy_CPU@main_isolate⇒Isolate.run()(Web⇒compute);large_lists⇒SliverList|SliverGrid|ListView.builder;ImageCache≤100MiB+cacheWidth;
  a11y_ux:Semantics_labels∧contrast≥4.5:1∧tap≥48px∧SafeArea(edge-to-edge)∧¬global_TextScaler.noScaling∧darkTheme+ThemeExtension∧3_err_doors;
  sec_masvs:flutter_secure_storage(v10+DataStore/AES-GCM,Keychain,¬EncryptedSharedPreferences)∧¬hardcode_keys(--dart-define≠secret⇒backend_proxy)∧FLAG_SECURE;
  models_interop:Freezed_3+json_serializable⊕primary_ctors/sealed;native⇒FFIgen/JNIgen+Build_Hooks≻Pigeon≻MethodChannel;
  platform:iOS(SPM_default¬CocoaPods,UIScene,iOS_15+);Android(16KB_page_aligned_NDK,edge-to-edge_API_35+,R8_fullMode);
  monorepo_flavors:Dart_Pub_Workspaces(workspace:+resolution:workspace);flavors(dev,staging,prod)⇒--flavor+--dart-define-from-file;
  test_audit:unit+widget+golden+Patrol_E2E;prod_audit⇒run(`python3 scripts/audit_flutter_app.py <dir> --format json`)∧MCP(`analyze_files`,`get_runtime_errors`);
  theme_conv:Δtheme⇒shared_theme_repo_flow∈root_convs;
}
§D{
  simple_state⇒ValueNotifier|ChangeNotifier|Riverpod_3_Notifier¬legacy_StateProvider|Bloc_boilerplate;
  complex_FSM⇒Bloc_9|Cubit+sealed_states¬setState_chains;large_layers⇒MVVM|Clean_Arch+Riverpod_3|Bloc_9+GetIt¬singletons;
  local_DB⇒Drift(SQL)⊕hive_ce|ObjectBox¬unmaintained_hive|raw_SQL;network⇒Dio(REST)⊕Ferry(GraphQL)¬bare_http;
  routing⇒go_router+go_router_builder(@TypedGoRoute)+StatefulShellRoute.indexedStack¬string_paths;
  OTA_hotfix⇒Shorebird;custom_lints⇒analysis_server_plugin¬legacy_analyzer_plugin;
  pre_release_audit⇒load(`references/app-production-audit.md`)+run(`scripts/audit_flutter_app.py --run-cli`)¬manual_grep_only;
}
§REF{
  workflow,CLI,Pub_Workspaces,flavors,Shorebird,SPM/UIScene,16KB_NDK,release→references/project-workflow.md;
  Dart_3.14,MVVM,Freezed_3,Riverpod_3,Bloc_9,GoRouter,Dio,secure_storage_v10,FFIgen/JNIgen/Hooks,Wasm,tests→references/dart-flutter-patterns.md;
  PR_diff_review_checklist(Dart,widgets,state,perf,a11y,platform,sec,pkgs,routing,l10n,DI)→references/flutter-code-review.md;
  full_app_production_audit_gates_and_scanner_flow→references/app-production-audit.md;
  auto_update,dark_mode,ThemeExtension,TextScaler,3_err_doors,l10n,offline,CI_gates→references/ux-and-consistency.md;
  OWASP_MASVS_2.1_12pt,secrets,TLS,biometrics,deep_links,WebView,FLAG_SECURE,obfuscation→references/security-masvs.md;
  Impeller_120fps,Slivers,Isolate,disposal,leak_tracker,ImageCache,analyze_size,R8_fullMode→references/optimization-playbook.md;
  audit_scorecard_template→assets/report-template.md;
  deterministic_flutter_scanner→scripts/audit_flutter_app.py;
}
§REL{
  ../design/references/mobile-design.md:mobile_first_UI,touch_targets;
  ../backend/references/firebase-backend.md:Firebase_auth,Firestore,functions;
  ../swift/SKILL.md:native_iOS,SPM,UIScene,FFIgen_ObjC;
  ../kotlin/SKILL.md:native_Android,JNIgen_Kotlin,16KB_NDK;
  ../testing/SKILL.md:unit_test_patterns,fakes,mocks;
  ../security/SKILL.md:backend_API_security_audit;
}
