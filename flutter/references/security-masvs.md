@REF:flutter/security-masvs
§BOUNDS{
  client=UNTRUSTED;enforce_authz+biz_rules@backend;
  static_strong:{MASVS-STORAGE,CRYPTO,NETWORK,PLATFORM,CODE};
  req_backend_or_runtime:{MASVS-AUTH(IDOR/BOLA),RESILIENCE(Play_Integrity/App_Attest),PRIVACY(SDK_telemetry/store_decl)};
}
§MASVS_12PT{
  1_secrets[MASVS-CRYPTO-2|CWE-798]:chk(pubspec_`.env`,grep_`dotenv`,`gitleaks`,APK_`assets/flutter_assets/`)⇒backend_proxy(¬`--dart-define`,¬obfuscation:extractable_via_`strings`);
  2_storage[MASVS-STORAGE-1|CWE-312]:chk(`SharedPreferences`+token/jwt/auth/pw/session)⇒`flutter_secure_storage`(Keychain/Keystore)+SQLCipher/AES_local_DB;
  3_logs[MASVS-STORAGE-2|CWE-532]:chk(`print(`,`debugPrint(`,Dio/HTTP_log_interceptors)⇒guard_`kDebugMode`∧¬log(auth_hdrs|toks|PII)∧scrub_breadcrumbs;
  4_tls[MASVS-NETWORK-1|CWE-295]:chk(`badCertificateCallback`)⇒remove_unconditionally_in_release(valid_staging_certs|debug_only_`SecurityContext`);
  5_cleartext[MASVS-NETWORK-1|CWE-319]:chk(`usesCleartextTraffic`,`NSAllowsArbitraryLoads`,`cleartextTrafficPermitted`)⇒HTTPS/TLS1.2+,`cleartextTrafficPermitted="false"`(`network_security_config.xml`),strict_ATS;
  6_biometrics[MASVS-AUTH-2]:chk(`local_auth`_bool_gate:`if(authenticated)`)⇒crypto_bind_to_Keychain/Keystore_auth_key+short_lived_server_toks(Frida_bypass_risk);
  7_deeplinks[MASVS-PLATFORM-1|CWE-939]:chk(`go_router`_`queryParameters`,intent_filters,iOS_URL_types)⇒verified_App_Links(`assetlinks.json`)+Universal_Links(`apple-app-site-association`)+strict_param_allowlist+re-authz;
  8_webview[MASVS-PLATFORM-2|CWE-749]:chk(`addJavaScriptChannel`,`NavigationDelegate`)⇒HTTPS_host_allowlist,disable_unused_JS/file_access,¬pass_session_toks_to_JS;
  9_native[MASVS-CODE-4]:insp(`android/app/src/`[Kt/Java],`ios/Runner/`[Swift/ObjC])⇒input_val,¬log/storage_leaks_missed_by_Dart;
  10_android_manifest[MASVS-PLATFORM-1|CWE-926]:chk(`allowBackup`,`exported="true"`,merged_release_manifest)⇒`android:allowBackup="false"`(or_strict_`dataExtractionRules`),`exported="false"`(non-entry),strip_plugin_perms(`tools:node="remove"`);
  11_screen_guard[MASVS-PLATFORM-3]:sensitive_screens(bank/health/OTP/PII)⇒Android_`WindowManager.LayoutParams.FLAG_SECURE`+iOS_`applicationWillResignActive`_obscure;
  12_deps[MASVS-CODE-3|CWE-1395]:run(`osv-scanner --lockfile=pubspec.lock`,`dartvulncheck`,`dart pub outdated`)∧audit_separately(Gradle,`ios/Podfile.lock`,vendored_`.aar`/`.xcframework`);upgrade|doc_`ignored_advisories`+CI_cron;
}
§RELEASE_PRIVACY{
  obfuscate[MASVS-RESILIENCE]:`--obfuscate --split-debug-info=build/symbols`+archive(symbols,iOS_dSYMs,Android_`mapping.txt`);
  attest[MASVS-AUTH|RESILIENCE]:Play_Integrity(Android)+App_Attest(iOS)|Firebase_App_Check+backend_authz;
  privacy[MASVS-PRIVACY]:verify_`PrivacyInfo.xcprivacy`(Apple)+Google_Play_Data_Safety==actual_SDK_telemetry;
}
