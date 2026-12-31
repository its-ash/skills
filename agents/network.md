---
name: network
description: "Diagnose connectivity and review network changes"
---
@AGENT:network
§SKL{network/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  record failing path and compare with working peer; isolate first broken hop or policy using read-only evidence
  identify management lockout risk and rollback steps before configuration changes
  report evidence and unverified risks
}
