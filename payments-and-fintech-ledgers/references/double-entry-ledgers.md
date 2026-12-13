@REF:double-entry-ledgers
§REL{../SKILL.md:parent;./webhooks-billing-reconciliation.md:webhooks_meters_reconciliation}
§WHEN{double_entry,immutable_ledger,TigerBeetle,Postgres_ledger,minor_units,reversing_entry,two_phase_pending,hot_account,FX_clearing,idempotency}
§PAT:LEDGER_SCHEMA{
  entities:{
    accounts:`(id,code,type∈{ASSET,LIABILITY,EQUITY,REVENUE,EXPENSE},currency,allow_negative_bool,created_at)`;
    journal_entries:`(id,idempotency_key UNIQUE,posted_at,effective_at,reference_type,reference_id,reverses_entry_id,metadata)`;
    ledger_lines:`(id,entry_id,account_id,direction∈{DEBIT,CREDIT},amount_minor BIGINT CHECK(amount_minor>0),currency)`
  };
  invariant:∀journal_entry,∀currency:SUM(DEBIT.amount_minor)==SUM(CREDIT.amount_minor);enforce_in_application_AND_via_deferred_DB_constraint_trigger_or_stored_procedure;
  derived_balance:true_balance=SUM(debits)-SUM(credits)(for_ASSET/EXPENSE)_or_SUM(credits)-SUM(debits)(for_LIABILITY/REVENUE/EQUITY);maintain_snapshot/cached_balance_row_updated_ONLY_inside_the_same_tx_that_inserts_ledger_lines,continuously_auditable_against_SUM(ledger_lines);
  reversals:void/refund_creates_new_JournalEntry_with_inverted_DEBIT/CREDIT_legs_referencing`reverses_entry_id`;enforce_DB_trigger_blocking`UPDATE`/`DELETE`on`journal_entries`and`ledger_lines`
}
§PAT:MINOR_UNITS_AND_FX{
  storage:BIGINT_minor_units(e.g.USD_cents=10^-2,JPY=10^0,BHD/KWD=10^-3,sub-cent_AI_metering=micro-dollars_10^-6);NEVER_floating-point;
  rounding:use_banker's_rounding(half-to-even)_or_explicit_allocation_algorithm(largest_remainder)_when_splitting_fees/taxes_so_sum(parts)===original_amount_to_the_exact_minor_unit;
  fx_entries:never_mix_currencies_in_1_balanced_sum;use_pair_of_FX_Clearing_accounts(Debit_User_USD/Credit_FX_Clearing_USD+Debit_FX_Clearing_EUR/Credit_User_EUR)_at_recorded_rate+spread_revenue_leg
}
§PAT:TIGERBEETLE_VS_POSTGRES{
  tigerbeetle:purpose-built_financial_accounting_DB(Zig,io_uring,strict_serializability,1M+_TPS,replicated_VSR);native_128-bit_amounts,linked_atomic_transfers,built-in_two-phase_pending_transfers(`PENDING`/`POST_PENDING`/`VOID_PENDING`+timeout),and_immutability_by_design;pair_with_PG_for_business_metadata;
  postgres_pattern:{
    locking:sort_involved`account_id`s_ascending_before`SELECT balance FROM accounts WHERE id = ANY($1) ORDER BY id FOR UPDATE`to_eliminate_deadlocks;
    isolation:use`READ COMMITTED`+explicit_sorted`FOR UPDATE`locks_for_predictable_high_concurrency,OR`SERIALIZABLE`+bounded_retry_on`SQLSTATE 40001`(serialization_failure);
    hot_accounts:system_clearing/fee/revenue_accounts_become_lock_bottlenecks⇒shard_into_N_sub-accounts(`fee_acct_00..31`,hash_by_tx_id)_and_aggregate_on_read/roll-up
  }
}
§PAT:TWO_PHASE_AND_IDEMPOTENCY{
  two_phase:authorization/payout_request→post_to_Pending/Held_account(reduces_available_balance,preserves_posted_balance)→on_settlement_capture_post_final_leg_and_release_hold(or_void_hold_on_expiry/decline);
  idempotency_tx:insert`(idempotency_key,request_sha256,status,response_json)`in_the_SAME_transaction_as_ledger_lines;on_duplicate_key:if_hash_matches→return_stored_response,if_hash_differs→return`409 Conflict`
}
§EDGE{
  negative_balance_race:check`available_balance >= amount`AFTER_acquiring_row_lock(`FOR UPDATE`),never_before;
  clock_skew:distinguish`effective_at`(business/settlement_date_for_accounting_close)_from`posted_at`(immutable_DB_UTC_insertion_time);
  partial_captures:card_auth_$100_captured_at_$85⇒void_remaining_$15_hold_atomically_on_capture
}
§CHK{
  [ ]Ledger_lines_append-only_with_DB_trigger_blocking_UPDATE/DELETE
  [ ]Every_JournalEntry_enforces_SUM(debits)==SUM(credits)_per_currency
  [ ]All_amounts_stored_as_BIGINT_minor_units+ISO_4217_currency
  [ ]Account_locks_acquired_in_deterministic_sorted_ID_order(or_TigerBeetle)
  [ ]Idempotency_key+payload_hash_stored_in_same_atomic_tx
}
