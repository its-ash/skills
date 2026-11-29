@REF:copy-pamm-mam
§REL{../SKILL.md:parent+workflow;mt4-mt5-reconciliation.md:Hedging_vs_Netting+10014;trader-funding-margin.md:margin_floor}
§WHEN{Copy_Trading,PAMM,MAM,lot_scaling,min_lot_0.01,partial_close,symbol_suffix,HWM,performance_fee,partial_redemption}
§R{
  models:{Copy:auto_replicate_into_follower_accts+per_sub_risk;MAM:master_alloc_across_separate_accts(lot|equity|mult|risk);PAMM:pooled_capital_single_strategy+unit/equity_P&L_split};
  copy_gate_chain(test_each_isolated):active_link→cross_server_symbol_map→Market_Watch_vis→vol_norm(≥0.01_min_lot,step)→follower_free_margin→copier_risk_filters→MT_order_accept;
  hwm_invariants:perf_fee_ONLY_on_net_new_gain_above_per_investor_post_fee_HWM(¬gross_equity,¬reset_down_on_drawdown);mgmt_fee_accrues_on_AUM_even_in_loss;
  partial_redemption_trap:mid_period_withdrawal⇒1:crystallize_accrued_perf_fee_on_withdrawn_share∧2:scale_HWM_down(`new_HWM = old_HWM * (1 - withdraw_pct)`)∧3:partial_close_open_PAMM_pos_proportionally_if_margin_threatened
}
§PAT:SCENARIOS{
  CPY-01(@P0,Min_Lot_Rounding_Floor):Master_0.50_lot@$50k,Follower_$500⇒raw_0.005_lot<0.01_min⇒enforce_configured_rule(skip+explicit_log∨floor_to_0.01_if_enabled)∧never_submit_invalid_vol(MT5_err_10014);
  CPY-02(@P0,Repeated_Partial_Close_Drift):Master_closes_40%_of_1.00_lot;Follower_holds_0.02⇒raw_0.008_partial⇒apply_documented_rounding(skip|round_0.01|wait_final),respect_volumeStep+min_remaining_lot,¬duplicate_MT4_tickets;
  CPY-03(@P1,Cross_Server_Symbol_Suffix_Contract):Master_EURUSD/GOLD→Follower_EURUSD.pro/XAUUSD.m|hidden_in_MarketWatch|diff_contract_size⇒alias/suffix_map_translates;hidden_auto_enables_or_explicit_err(¬silent_drop);contract_size_mismatch_validated_pre_1to1_copy;
  CPY-04(@P0,Hedging_Master_to_Netting_Follower):MT4/MT5_Hedging_Master_simultaneous_Long+Short_EURUSD→MT5_Netting_Follower⇒block_Netting_subscription_to_Hedging_strategy∨deterministic_net_reduction(0_orphan_ticket_drift);
  CPY-05(@P1,Startup_Mode_Restart_Dedup):NEW_TRADES_ONLY_vs_COPY_EXISTING+copier_crash/restart⇒NEW_TRADES_ONLY_baselines_open_book(¬copy_legacy);COPY_EXISTING_replicates_once∧persistent_trade_map_prevents_dup_reentry_on_restart;
  CPY-06(@P0,Unsubscribe_Subscription_SL):Unsubscribe_or_sub_SL_breach(e.g.-$2000_floating)⇒unsub_obeys_mode(close_all_vs_detach_open);sub_SL_executes_exact_mode(close_all|close_unprofitable_only|pause_new);
  CPY-07(@P0,PAMM_MAM_HWM_Valuation_Hurdle):mid_cycle_joiner,post_fee_HWM_reset,drawdown_recovery,hard_vs_soft_hurdle⇒per_investor_HWM(unit_price@PAMM,equity_peak@MAM);recovery_charges_only_above_post_fee_HWM;new_deposit@equity_MAM⇒HWM+=deposit;
  CPY-08(@P0,PAMM_Mid_Period_Partial_Withdrawal):investor_partial_withdrawal_while_positions_open_near_margin_call⇒crystallize_perf_fee_on_withdrawn_share+scale_HWM(`HWM*(1-withdraw_pct)`)+notify_manager(auto_confirm_timeout_e.g.30m)+proportional_partial_close_open_pos_to_prevent_margin_call/stopout
}
§CHK{
  verify_via_CLI:run(`python3 scripts/validate_ledger_invariants.py`)_for_HWM_partial_withdrawal_math;
  check_zero_MT5_10014_errors_across_small_follower_boundary_matrix
}
