---
name: payments
description: "AUTO_INVOKE(silent)⇔prompt∈{payments,Stripe,ledger,webhooks,billing,reconciliation}|SUB:{settlement,refunds}"
---
@SKL:payments
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ store currency and exact amounts
  balance entries per currency and reverse via linked postings
  guard ⇒ verify webhook signature on raw body
  durably deduplicate events before acknowledging
}
§D{
  unknown settlement ⇒ show pending and reconcile before retry
  bind operation key to account and payload
  verify ⇒ replay duplicate and out-of-order events
  check concurrent refunds, rounding and ledger to provider totals
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  postings,holds→references/double-entry-ledgers.md
  Stripe,metering→references/webhooks-billing-reconciliation.md
  patterns(settlement,refunds)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../database/SKILL.md:Postgres_isolation_locks_UUIDv7_outbox
  ../security/SKILL.md:HMAC_CSP_SRI_secrets_auth
  ../backend/SKILL.md:idempotent_APIs_queues_DLQ
}
