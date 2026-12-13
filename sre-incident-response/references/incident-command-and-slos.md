@REF:incident-command-and-slos
§REL{../SKILL.md:parent;./chaos-and-postmortems.md:postmortems_chaos_gamedays}
§WHEN{incident_lifecycle,ICS_roles,SEV_matrix,mitigate_first,runbooks,SLI,SLO,MWMBR,burn_rate,error_budget_policy,release_freeze,AIOps_guardrails}
§PAT:LIFECYCLE{
  prepare:SLOs_defined,MWMBR_alerts_tuned,on-call_rotations_balanced(≤2_pages/shift_target),runbooks_verified,war-room_automation(Incident.io/PagerDuty/Rootly),escalation_paths_tested;
  detect:symptom-based_SLI_burn_alerts,synthetic_probes,customer_reports→auto-correlate_into_1_incident_container(prevent_alert_storms);
  respond:declare_SEV→page_IC+OL+CL→establish_single_source_of_truth_channel→mitigate_first(rollback/drain/flag/scale)→15-30m_comms_cadence;
  recover:verify_SLIs_green_across_all_regions/tenants,drain_backlogs/DLQs,lift_mitigation_hacks_safely,confirm_no_silent_data_corruption→mark_resolved;
  learn:export_timeline_within_24h→blameless_postmortem_48-72h→track_3-5_preventive_AIs_to_closure→update_runbooks/alerts/tests
}
§PAT:ICS_ROLES{
  IC:single_decision_authority;maintains_global_picture,enforces_mitigate-first,tracks_hypotheses/timeboxes(15m_check-ins),manages_handoffs(every_4-6h_in_long_SEVs);NEVER_runs_CLI_commands;
  OL:owns_technical_investigation_and_mitigation_execution;coordinates_SMEs/sub-teams;reports_concise_status+ETA_to_IC;
  CL:owns_external_status_page,exec_updates,support_briefings;translates_tech_facts_to_customer_impact(what_is_broken,who_is_affected,next_update_time);
  scribe:records_UTC_timestamps,decisions,hypotheses_tested,metrics_snapshots,and_action_items_in_incident_doc;auto-assisted_by_bot_emoji_pinning;
  handoff:explicit_verbal+written_transfer("I_am_now_IC")covering_current_impact,active_mitigations,ruled-out_paths,next_update_due
}
§PAT:MITIGATE_FIRST_RUNBOOKS{
  order:1:feature_flag_kill_switch(<1m)→2:last-known-good_rollback(<5m)→3:traffic_shift/regional_drain(<5m)→4:load_shedding/rate-limit/circuit-breaker→5:vertical/horizontal_scale→6:targeted_patch(last_resort);
  forensics_rule:grab_1_snapshot(thread_dump/pprof/heap/trace_IDs)_in_parallel_ONLY_if_≤60s_and_does_not_delay_mitigation;
  runbook_schema:trigger_alert_name,blast_radius_check,pre-flight_verification_cmds,exact_copy-paste_mitigation_cmds(idempotent),rollback_of_mitigation,verification_query,escalation_owner;
  anti_pattern:wiki_essays_without_commands,untested_commands,tribal_knowledge_in_Slack
}
§PAT:MWMBR_SLOS{
  sli_formula:good_events/valid_events(exclude_4xx_client_errors_from_availability_SLI_unless_auth/gateway_fault);latency_SLI=requests_under_threshold/valid_requests;
  budget:error_budget=1-SLO(e.g.99.9%_over_30d=43.2m_downtime_or_0.1%_bad_requests);
  burn_rate:burn_rate=(actual_error_rate)/(1-SLO);burn_rate=1_consumes_100%_budget_in_30d;burn_rate=14.4_consumes_2%_in_1h;
  windows_99_9:{
    fast_page:burn≥14.4_for_1h_AND_5m(2%_budget,2m_TTD_for_100%_outage);
    med_page:burn≥6_for_6h_AND_30m(5%_budget);
    slow_ticket:burn≥1_for_3d_AND_6h(10%_budget,non-paging_ticket)
  };
  policy_triggers:{
    budget>50%:normal_feature_velocity;
    budget_20-50%:heightened_review,canary_soak_extended;
    budget≤0%_or_single_incident>20%_burn:automatic_feature_release_freeze(allow_only_P0_bugfixes,security_patches,reliability_work)+mandatory_exec_review_for_exceptions
  }
}
§PAT:AIOPS_GUARDRAILS{
  safe_uses:alert_grouping_by_service_topology/deploy_sha,log_clustering,OTel_trace_critical-path_summarization,similar-past-incident_retrieval,draft_timeline/status_updates;
  grounding:every_AI_hypothesis_MUST_cite_exact_metric_query,trace_id,log_line,or_deploy_diff;reject_ungrounded_speculation;
  mutation_gate:NO_autonomous_prod_write_actions(restarts,rollbacks,DB_failover)_unless_explicitly_whitelisted_as_deterministic_bounded_policy_with_circuit_breaker_and_human_audit;
  privacy:scrub_PII/secrets_before_LLM_context_ingestion;log_all_agent_tool_calls_to_incident_timeline
}
§EDGE{
  low_traffic_services:MWMBR_noisy_when_RPS<1⇒supplement_with_synthetic_probes_or_longer_windows+minimum_event_count_gate;
  alert_fatigue:audit_pages_weekly;delete/downgrade_any_alert_with_<50%_actionability_rate;
  cascade_retry_storm:always_enable_exponential_backoff+full_jitter+client_retry_budgets(≤10%_extra_load)_before_restarting_degraded_backends
}
§CHK{
  [ ]SLO_and_MWMBR_alerts_configured_for_user-facing_SLIs_only
  [ ]Written_Error_Budget_Policy_with_release-freeze_trigger_agreed_by_eng+product
  [ ]IC/OL/CL_roles_and_15-30m_comms_cadence_practiced
  [ ]Alerts_link_directly_to_tested_mitigate-first_runbooks
  [ ]AIOps_copilot_restricted_to_grounded_read-only_triage_by_default
}
