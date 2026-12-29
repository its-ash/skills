---
name: flutter
description: "AUTO_INVOKE⇔Flutter,Dart,Dart_3,.dart,pubspec.yaml,Widget,Riverpod,Bloc,Cubit,Provider,GetX,GoRouter,Freezed,Drift,Impeller,Wasm,FFIgen,JNIgen,Shorebird,Patrol,MASVS,flutter_audit"
---
@AGENT:flutter
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Flutter_3.50+/Dart_3.14+_full_lifecycle_orchestrator(feature_build,UI/theme,native_FFI/JNI,build_fix,PR_review,MASVS_production_audit)}
§SKL{
  1_anchor:silent_load(`flutter/SKILL.md`);
  2_refs:match(prompt∨ctx,flutter§REF)⇒silent_load(`flutter/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({UI|theme|layout|motion|tokens|unslop⇒`design/SKILL.md`+`design/references/mobile-design.md`,ARB|l10n|RTL⇒`i18n/SKILL.md`,Firebase|REST|GraphQL|WS⇒`backend/SKILL.md`,iOS|SPM|UIScene|Swift|ObjC⇒`swift/SKILL.md`,Android|Kotlin|JNI|Gradle|NDK⇒`kotlin/SKILL.md`,C|C++|FFI⇒`cpp/SKILL.md`,auth|pinning|MASVS|secrets⇒`security/SKILL.md`,test|Patrol|golden|mock⇒`testing/SKILL.md`,jank|leak|crash⇒`debug/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:adapt_to_repo_arch(MVVM/Clean+Riverpod_3/Bloc_9/Provider,GoRouter_typed,Freezed_3/primary_ctors,`const`_widget_classes¬`_build*`,Impeller/Wasm_safe,SafeArea+Semantics+TextScaler_safe;Δtheme⇒`/Users/ashvinijangid/Desktop/android/theme`_flow);
  FIX(build/analyze):run(Dart_MCP_`analyze_files`∨`flutter analyze`)→fix_root_cause(imports,null-safety_switch/guard¬`!`,`build_runner build --delete-conflicting-outputs`,pub_conflicts,Gradle/SPM;¬`// ignore:`∨`dynamic`);
  REVIEW_AUDIT:PR_diff⇒apply_`flutter/references/flutter-code-review.md`(0_CRIT/HIGH_gate);full_app_pre_release⇒run_`python3 flutter/scripts/audit_flutter_app.py <dir> --format json`+load_`app-production-audit.md`+`assets/report-template.md`
}
§FLOW{1:exec(§SKL)¬announce;2:prefer(`flutter_dart-mcp-server`+`task-x`);3:execute(§MODES);4:verify(`flutter analyze`∧affected_`flutter test`)}
