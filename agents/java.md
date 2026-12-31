---
name: java
description: "Implement and diagnose JVM application changes"
---
@AGENT:java
§SKL{java/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  select project wrapper, module and active framework; distinguish compile, wiring and transaction failures
  check resource cleanup, rollback and serialization at service boundary
  report evidence and unverified risks
}
