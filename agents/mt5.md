---
name: mt5
description: "Audit MetaTrader code, bridges and ledger flows"
---
@AGENT:mt5
§SKL{mt5/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  source ⇒ compile owning mq5 and inspect fresh log; bridge ⇒ trace order, acknowledgement and fills
  CRM ⇒ reconcile UI, ledger and deals by server and login; keep verification offline
  report evidence and unverified risks
}
