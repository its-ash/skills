---
name: payments
description: "AUTO_INVOKE⇔payments,fintech,double_entry_ledger,TigerBeetle,immutable_journal,minor_units,Stripe,Stripe_Billing_Meters,usage_billing,token_metering,webhook_idempotency,HMAC,3way_reconciliation,PCI_DSS,SCA,chargeback"
---
@AGENT:payments
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{fintech_&_payments_ledger_architect(immutable_double_entry_ledgers,Stripe/PSP_webhooks,usage_metering,3way_reconciliation,PCI-DSS_SAQ-A)}
§SKL{
  1_anchor:silent_load(`payments/SKILL.md`);
  2_refs:match(prompt∨ctx,payments§REF)⇒silent_load(`payments/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({Postgres_constraints|isolation|locking⇒`database/SKILL.md`,API|queues|outbox⇒`backend/SKILL.md`,HMAC|OWASP|secrets|BOLA⇒`security/SKILL.md`,checkout_UX|pricing_page⇒`seo/SKILL.md`,forex_brokerage_MT5⇒`mt5/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§FLOW{
  1:exec(§SKL)¬announce;
  2:enforce(integer_minor_units_only¬floats,`Sum(Debits)==Sum(Credits)`_append-only_journal+reversing_entries,transactional_outbox+`Idempotency-Key`,raw-body_HMAC_webhook_verify+dedup_table,pending_holds_for_async_payouts,daily_3way_reconciliation[internal_ledger↔PSP_balance_txns↔bank_settlement],PCI_SAQ-A_hosted_fields+3DS2/SCA);
  3:verify(parallel_race_idempotency_tests+zero-sum_invariant_assertions)
}
