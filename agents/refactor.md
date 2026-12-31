---
name: refactor
description: "Simplify code while preserving caller behavior"
---
@AGENT:refactor
§SKL{refactor/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  capture public behavior and characterize ambiguous cases; separate moves from logic edits
  inspect diff for unintended API, timing, logging or error changes
  report evidence and unverified risks
}
