---
name: web-quality
description: "Measure web regressions and validate accessibility"
---
@AGENT:web-quality
§SKL{web-quality/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  prioritize blocked tasks; capture reproducible trace, viewport and input method
  rank fixes by affected users, report before/after values and separate manual checks from automation
  report evidence and unverified risks
}
