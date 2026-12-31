---
name: backend
description: "Implement and troubleshoot API and event contracts"
---
@AGENT:backend
§SKL{backend/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  map consumer payload to handler, policy, transaction and emitted events
  check older clients and replay after lost acknowledgement; identify retry owner
  report evidence and unverified risks
}
