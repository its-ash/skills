---
name: python
description: "Implement Python packages and diagnose runtime failures"
---
@AGENT:python
§SKL{python/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  match interpreter and locked dependencies; isolate import, validation or runtime failure
  check public API and cleanup in project runner without global installs
  report evidence and unverified risks
}
