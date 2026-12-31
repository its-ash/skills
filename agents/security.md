---
name: security
description: "Review defensive controls and harden applications"
---
@AGENT:security
§SKL{security/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  review ⇒ map principal to protected resource; hardening ⇒ implement narrow control at trusted boundary
  verify isolation locally and redact evidence; host audits stay read-only
  report evidence and unverified risks
}
