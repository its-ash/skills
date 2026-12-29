@REF:flutter/ux-and-consistency
§UPDATE{
  Shorebird(`shorebird_code_push`):{plat:Android+iOS;scope:Dart_OTA_only(silent_bg,next_relaunch);force:custom_UI(`ShorebirdUpdater`);caveat:¬native/assets/plugins;¬`await checkForUpdate()`∈`initState`(use_`.then()`)};
  PlayCore(`in_app_update`):{plat:Android_API21+;scope:full_APK/AAB;force:`performImmediateUpdate()`|`startFlexibleUpdate()`;caveat:Play_install_req;throws_unimpl@iOS};
  `in_app_update_flutter`:{plat:Android+iOS13+;scope:PlayCore+StoreKit_sheet;force:native_Android|custom_dialog+StoreKit_iOS;caveat:iOS_¬OS_block,phys_device_test};
  `upgrader`+`firebase_remote_config`:{plat:Android+iOS;scope:store_redirect;force:server_`min_supported_version`;fit:mandatory_breaking/sec_updates};
}
§THEME{
  root:`MaterialApp`⇒{`theme`,`darkTheme`,`themeMode`(def:`ThemeMode.system`+persisted_override∈`SharedPreferences`|settings_repo)};
  palettes:`ColorScheme.fromSeed`(or_`flex_color_scheme`|`flex_seed_scheme`)@(`Brightness.light`∧`Brightness.dark`);
  custom_tokens:`ThemeExtension<T>`(`copyWith`+`lerp`)∈both_light_and_dark_`ThemeData.extensions`;
  anti_pattern:hardcoded_`Colors.white|black|...`∨`Color(0xFF...)`∉theme_files⇒replace(`Theme.of(context).colorScheme.*`|`ThemeExtension`);
}
§TEXT_SCALER{
  ban:deprecated_`textScaleFactor`⇒`MediaQuery.textScalerOf(context)`+`textScaler.scale(base)`(Android_14+_nonlinear);
  no_double_scale:pass_unscaled_base_to_`Text`(Flutter_scales_1x);
  no_global_lock:¬`TextScaler.noScaling`|`MediaQuery.withNoTextScaling`@app_root;dense_chrome_only⇒`MediaQuery.withClampedTextScaling(minScaleFactor:1.0,maxScaleFactor:1.5)`;
  in_app_slider:compose_with_system_`TextScaler`∈`MaterialApp.builder`¬discard_OS_setting;
  resilience:`SizedBox(height:...)`→`ConstrainedBox(minHeight:...)`;scrollable_screens;`maxLines`+`TextOverflow.ellipsis`;widget_tests@`TextScaler.linear(1.5|2.0)`;
}
§ERR_DOORS{
  pre_`runApp()`:wire_all_3:{
    1:`FlutterError.onError`(sync_build/layout/paint;debug:`presentError`+Crashlytics/Sentry);
    2:`PlatformDispatcher.instance.onError`(uncaught_async/plugin,replaces_`runZonedGuarded`;return_`true`);
    3:`ErrorWidget.builder`(replaces_release_grey_box_with_safe_fallback)
  };
}
§L10N_OFFLINE{
  l10n:req(`flutter_localizations`,`intl: any`,`flutter: generate: true`,root_`l10n.yaml`[`synthetic-package: false`,`nullable-getter: false`]);FAIL_on_`package:flutter_gen/`(deprecated_Flutter_3.32);chk_RTL;
  offline:`connectivity_plus`=interface_only(¬captive_portal/DNS)⇒pair(`internet_connection_checker_plus`[¬dispose_singleton]|`SocketException`/`ClientException`+offline_banner+Retry);
}
§MULTI_APP_CI{
  distribute:`dart run skills@ add <repo> --all`+`dart run skills@ get`(Dart_3.12+`package:skills`,tracks_`.config/dart_skills/skills_config.json`);or_bundle_in_shared_pkg(`skills/<pkg>-app-auditor/SKILL.md`);symlink_`.agents/skills/`↔`.claude/skills/`;
  lint_baseline:shared_`analysis_options.yaml`(`very_good_analysis`|team_pkg)+`strict-casts/inference/raw-types`+`avoid_print`+`cancel_subscriptions`+re-enable_`prefer_const_*`;graduate_custom_rules→Dart_3.10+_`analysis_server_plugin`(`plugins:`);opt:DCM(550+_rules)+`dart mcp-server`;
  ci_gates:{
    PR:`python3 scripts/audit_flutter_app.py . --run-cli --strict`+`flutter analyze`+`flutter test`(`leak_tracker_flutter_testing`);
    weekly:`osv-scanner scan source --lockfile=pubspec.lock`(fail_rc_1|128)+`dartvulncheck`+`gitleaks`+Gradle+`ios/Podfile.lock`;
    release:`flutter build appbundle --release --obfuscate --split-debug-info=build/symbols --analyze-size --target-platform android-arm64`+archive(`build/symbols`,dSYMs,`mapping.txt`)+DevTools_size_diff
  };
}
