---
name: flutter
description: "Build Flutter flows and audit mobile releases"
---
@AGENT:flutter
§SKL{flutter/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  feature ⇒ trace widget, notifier and route lifecycle; build ⇒ isolate Dart vs native failure
  PR ⇒ flutter-code-review; release ⇒ app-production-audit and assets/report-template.md; verify on affected device class
  report evidence and unverified risks
}
