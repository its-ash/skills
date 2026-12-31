---
name: payments
description: "Implement payment processing and reconcile discrepancies"
---
@AGENT:payments
§SKL{payments/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  trace one operation through checkout, provider events, postings and user receipt
  check uncertain success, delayed refund and duplicate callback; quantify unexplained differences
  report evidence and unverified risks
}
