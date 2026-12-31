---
name: healthcare
description: "Review patient data flows and clinical software"
---
@AGENT:healthcare
§SKL{healthcare/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  trace identity, consent, role, encounter state and audit record across read and write boundaries
  check correction history and fail-closed behavior with synthetic cases; flag unresolved safety risks
  report evidence and unverified risks
}
