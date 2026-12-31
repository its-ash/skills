---
name: flutter
description: "AUTO_INVOKE(silent)⇔prompt∈{Flutter,Dart,Riverpod,Bloc,GoRouter,Shorebird,MASVS}|SUB:{widgets,app audit}"
---
@SKL:flutter
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ follow existing state ownership, theme and routes
  dispose controllers and subscriptions
  guard ⇒ check mounted after async gaps
  retain form state and announce validation via Semantics
}
§D{
  navigation during fetch ⇒ ignore stale result
  small screen ⇒ respect insets, keyboard and text scaling
  verify ⇒ flutter analyze and affected flutter test
  audit ⇒ scripts/audit_flutter_app.py with manual review of flagged paths
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  build,flavors→references/project-workflow.md
  widgets,state→references/dart-flutter-patterns.md
  PR review→references/flutter-code-review.md
  release audit→references/app-production-audit.md
  theme,a11y→references/ux-and-consistency.md
  MASVS,storage→references/security-masvs.md
  jank,memory→references/optimization-playbook.md
  audit_scorecard_template→assets/report-template.md
  deterministic_flutter_scanner→scripts/audit_flutter_app.py
  patterns(widgets,app audit)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../design/references/mobile-design.md:mobile_first_UI,touch_targets
  ../backend/references/firebase-backend.md:Firebase_auth,Firestore,functions
  ../swift/SKILL.md:native_iOS,SPM,UIScene,FFIgen_ObjC
  ../kotlin/SKILL.md:native_Android,JNIgen_Kotlin,16KB_NDK
  ../testing/SKILL.md:unit_test_patterns,fakes,mocks
  ../security/SKILL.md:backend_API_security_audit
}
