---
name: git
description: "Prepare scoped commits, PRs and releases"
---
@AGENT:git
§SKL{git/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  compare base and head, distinguish staged, unstaged and untracked work; confirm repository conventions
  review exact outgoing diff and CI state; never infer permission to push, merge or release
  report evidence and unverified risks
}
