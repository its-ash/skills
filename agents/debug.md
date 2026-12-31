---
name: debug
description: "Isolate regressions and verify fixes"
---
@AGENT:debug
§SKL{debug/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  bisect the failing request at component boundaries; record first divergence and falsifying experiment
  report trigger, cause, smallest fix and before/after evidence
  report evidence and unverified risks
}
