@REF:implementation
@PARENT:[flutter](../SKILL.md)
§SCOPE{optional patterns for widgets and app audit; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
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
  test_audit:unit+widget+golden+Patrol_E2E;prod_audit⇒run(`python3 ../scripts/audit_flutter_app.py <dir> --format json`)∧MCP(`analyze_files`,`get_runtime_errors`);
  theme_conv:Δtheme⇒shared_theme_repo_flow∈root_convs;
}
§D{
  simple_state⇒ValueNotifier|ChangeNotifier|Riverpod_3_Notifier¬legacy_StateProvider|Bloc_boilerplate;
  complex_FSM⇒Bloc_9|Cubit+sealed_states¬setState_chains;large_layers⇒MVVM|Clean_Arch+Riverpod_3|Bloc_9+GetIt¬singletons;
  local_DB⇒Drift(SQL)⊕hive_ce|ObjectBox¬unmaintained_hive|raw_SQL;network⇒Dio(REST)⊕Ferry(GraphQL)¬bare_http;
  routing⇒go_router+go_router_builder(@TypedGoRoute)+StatefulShellRoute.indexedStack¬string_paths;
  OTA_hotfix⇒Shorebird;custom_lints⇒analysis_server_plugin¬legacy_analyzer_plugin;
  pre_release_audit⇒load(`app-production-audit.md`)+run(`../scripts/audit_flutter_app.py --run-cli`)¬manual_grep_only;
}
