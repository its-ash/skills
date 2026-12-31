---
name: typescript
description: "Resolve type errors and design typed interfaces"
---
@AGENT:typescript
§SKL{typescript/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  identify owning tsconfig and first failing assignment; distinguish runtime input from declaration mismatch
  check downstream inference and emitted API without weakening compiler settings
  report evidence and unverified risks
}
