---
name: payments-and-fintech-ledgers
description: "AUTO_INVOKE(silent)⇔prompt∈{payments,fintech,ledger,double_entry,immutable_ledger,TigerBeetle,Postgres_ledger,minor_units,Stripe,Stripe_Billing_Meters,usage_billing,token_metering,webhook,HMAC,idempotency_key,reconciliation,3-way_reconciliation,PSP,chargeback,dispute,PCI_DSS,SAQ-A,SCA,3DS2,outbox,money_math,settlement,payout}|SUB:{double-entry-ledgers,webhooks-billing-reconciliation}"
---
@SKL:payments-and-fintech-ledgers
§R{
  double_entry:model_ALL_money_movement_as_an_immutable_append-only_double-entry_ledger(every_JournalEntry_sums_debits==credits_per_currency);NEVER_store_a_mutable_`balance`_column_as_source_of_truth;
  reversals_only:NEVER`UPDATE`or`DELETE`posted_ledger_entries;correct_mistakes_or_refunds_solely_via_compensating_reversing_entries_linked_to_original_entry_id;
  integer_math:store_and_compute_ALL_amounts_as_signed_64-bit_integers_in_minor_units(cents/satoshis/sub-units)+ISO_4217_currency_code;NEVER_use_IEEE-754`float`/`double`;for_FX/split_allocations,assign_rounding_remainders_deterministically_so_sum==total;
  ledger_engine:use_TigerBeetle_for_extreme_throughput/contention(1M+_TPS,strict_serializability,built-in_two-phase_pending_transfers);use_PostgreSQL_with_explicit_account_row_locks(`SELECT...FOR UPDATE`in_sorted_account_id_order)_or`SERIALIZABLE`_isolation+retry_for_standard_SaaS/fintech;
  two_phase_holds:model_authorizations,payouts_in_flight,and_escrows_as_two-phase_pending_transfers(Pending→Post|Void_with_expiry)¬deducting_and_hoping;
  idempotency:require_client-generated_deterministic`Idempotency-Key`(UUIDv7_or_canonical_hash_of_operation_scope)_on_ALL_payment_and_ledger_writes;persist_key+request_hash+response_in_same_DB_tx;reject_same_key_with_different_payload(409/422);
  webhook_pipeline:bulletproof_5-step_ingest:1:verify_HMAC_signature_over_RAW_request_bytes(constant-time_compare+timestamp_replay_window≤5m)→2:dedup_via_DB`UNIQUE(psp,event_id)`→3:refetch_canonical_state_from_PSP_API_for_high-value_transitions→4:atomic_DB_tx(ledger+business_state+outbox)→5:return`200 OK`fast;
  usage_metering:emit_idempotent_usage_events(UUID`identifier`+timestamp+customer_id+value)_to_Stripe_Billing_Meters(or_internal_rating_ledger)_for_AI-token/API_usage;pre-aggregate_high-frequency_streams_in_bounded_windows_before_billing_API_calls;
  reconciliation:run_automated_daily_3-way_reconciliation(PSP_settlement_report↔Internal_Ledger↔Bank_Statement);auto-classify_timing_differences(in-flight_payouts)_vs_true_breaks;page_finance/SRE_on_unmatched_variance>0;
  pci_scope:minimize_PCI-DSS_4.0.1_scope_to_SAQ-A_via_PSP-hosted_fields/Elements/Checkout_tokens(PAN/CVV_never_touches_your_servers/logs);enforce_CSP+SRI_on_payment_pages(PCI_v4_req_6.4.3/11.6.1);
  sca_and_disputes:support_3DS2/SCA_async_challenges(`requires_action`)_without_losing_cart_state;model_chargebacks/disputes_as_explicit_state_machines(open→evidence_submitted→won|lost)_with_immediate_dispute_reserve_ledger_entry_and_deadline_alerts
}
§D{
  wallet_balance_updates⇒immutable_double-entry_ledger+derived/cached_balance¬`UPDATE users SET balance=balance-10`;
  extreme_hot-account_contention(>5k_TPS_on_1_merchant/clearing_account)⇒TigerBeetle(or_sharded_clearing_sub-accounts)¬single_PG_row_lock;
  webhook_arrives_out-of-order_or_duplicated⇒`UNIQUE(event_id)`+state-machine_monotonic_guard+PSP_API_refetch¬blindly_overwriting_order_status;
  AI_token_or_API_usage_billing⇒Stripe_Billing_Meters_with_deterministic_event_IDs+internal_usage_ledger¬synchronous_per-request_Stripe_calls;
  card_collection_UI⇒PSP_Elements/Hosted_Checkout(SAQ-A)+strict_CSP/SRI¬custom_card_form_posting_to_backend;
  currency_FX_conversion⇒dedicated_FX_clearing_accounts_per_currency(2_balanced_legs)¬single_cross-currency_journal_entry
}
§REF{
  double_entry_schema,reversals,minor_units,TigerBeetle_vs_PG_serializable,hot_account_sharding,two_phase_pending,FX_clearing→references/double-entry-ledgers.md;
  webhook_5step_pipeline,idempotency_keys,Stripe_Billing_Meters_AI_tokens,3way_reconciliation,PCI_DSS_4_SAQ-A,SCA_3DS2,chargeback_state_machine→references/webhooks-billing-reconciliation.md
}
§REL{
  ../database-design/SKILL.md:Postgres_isolation_locks_UUIDv7_outbox;
  ../secure-coding/SKILL.md:HMAC_CSP_SRI_secrets_auth;
  ../backend-development/SKILL.md:idempotent_APIs_queues_DLQ
}
