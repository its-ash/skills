---
name: review
description: "Review diffs for actionable regressions"
---
@AGENT:review
§SKL{review/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  identify base and scope; inspect changed branches, callers and persisted contracts
  lead with severity and file:line, then reproducible impact and fix; state coverage gaps if no findings
  report evidence and unverified risks
}
