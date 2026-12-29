@REF:chaos-and-postmortems
§REL{../SKILL.md:parent;./incident-command-and-slos.md:ICS_MWMBR_runbooks}
§WHEN{blameless_postmortem,COE,contributing_factors,action_items,chaos_engineering,steady_state,blast_radius,AWS_FIS,LitmusChaos,Chaos_Mesh,game_day}
§PAT:BLAMELESS_POSTMORTEM{
  trigger:mandatory_for_all_SEV0/SEV1/SEV2,budget_burn>10%,data_integrity_issues,and_high-risk_near-misses;draft_within_48h,review_within_5_business_days;
  culture:systems_thinking(Dekker/Allspaw);humans_are_part_of_complex_adaptive_systems;replace_"X_ran_wrong_cmd"_with_"CLI_allowed_unconfirmed_prod_drop_without_guardrail";
  structure:{
    summary:1-paragraph_impact(duration,affected_users/%,revenue/SLO_burn,mitigation);
    timeline:UTC_timestamps_from_trigger→detect→declare→mitigate→recover(compute_TTD,TTM,TTR);
    contributing_factors:multiple_coupled_causes(technical,process,observability,deploy_safety)¬single_"root_cause"_myth;
    what_went_well:explicitly_document_working_defenses(alerts,rollbacks,IC_handoffs);
    where_we_got_lucky:capture_near-miss_amplifiers_that_could_have_made_it_worse;
    action_items:3-5_high-leverage_AIs_max(prevent,detect_faster,mitigate_faster)
  };
  ai_governance:every_AI_has_single_owner+Jira/Linear_ID+priority(P0/P1)+due_date;track_30-day_AI_closure_SLA(>90%_target);ban_vague_AIs("be_more_careful","add_monitoring")
}
§PAT:CHAOS_ENGINEERING{
  method:1:define_steady-state_hypothesis(quantitative_business/SLI_metrics)→2:hypothesize_continuation_under_fault→3:inject_real-world_fault_in_smallest_blast_radius→4:observe_divergence_or_abort→5:fix_weakness_and_automate_regression_test;
  blast_radius_ladder:staging/shadow→single_canary_pod(1%_traffic)→single_service_instance→single_AZ→multi-service_dependency_blackhole→regional_evacuation;
  abort_guardrails:mandatory_automated_stop_conditions(error_rate>threshold,p99_breach,SLO_fast-burn,circuit-breaker_open)+manual_big-red-button_kill_switch;auto-rollback_fault_on_control-plane_loss;
  fault_catalog:network_latency/jitter/packet_loss,DNS_failure,TLS_cert_expiry,dependency_5xx/timeout,AZ_blackhole,DB_primary_failover,disk_full,CPU/memory_pressure,clock_skew
}
§PAT:CHAOS_TOOLING{
  aws_fis:AWS_Fault_Injection_Service;native_IAM_scoped_actions(EC2_stop/terminate,RDS_failover,EKS_pod_delete,AZ_power_interruption,network_blackhole);attach_CloudWatch_alarm_StopConditions_on_every_experiment_template;
  chaos_mesh:CNCF_Kubernetes-native_CRDs(`PodChaos`,`NetworkChaos`,`IOChaos`,`DNSChaos`,`TimeChaos`,`HTTPChaos`);workflow_scheduling+namespace/label_selectors+RBAC_guardrails;
  litmus_chaos:CNCF_Kubernetes+multi-cloud_chaos_platform(`ChaosEngine`,`ChaosExperiment`);built-in_steady-state_Probes(HTTP,Cmd,PromQL,K8s)_for_automated_pass/fail_and_CI/GitOps_gating;
  ci_continuous:graduate_solved_incident_failure_modes_into_scheduled_low-blast_prod_experiments_so_regressions_cannot_re-enter
}
§PAT:GAME_DAYS{
  cadence:quarterly_2-4h_scheduled_exercises_involving_eng+SRE+on-call+support;announced_first→semi-announced_for_mature_teams;
  scenarios:primary_region_evacuation,DB_backup_restore_to_point-in-time(verify_RTO/RPO),third-party_PSP/auth_outage,expired_TLS/JWT_key_rotation,message_broker_partition;
  execution:assign_Game_Day_Master(injects_fault+holds_kill_switch)+acting_IC/OL/CL(practices_real_runbooks_and_tools);measure_TTD/TTM_and_runbook_gaps;
  output:mini-postmortem_with_tracked_runbook_and_architecture_fixes_before_next_quarter
}
§EDGE{
  prod_chaos_prereq:NEVER_run_prod_chaos_before_having_working_SLOs,automated_rollback,and_verified_observability;fix_known_fragilities_first;
  zombie_faults:always_set_hard_TTL/duration_on_network/iptables/tc_rules_so_control-plane_crash_cannot_leave_fault_stuck_open;
  postmortem_theater:reading_docs_without_enforcing_AI_closure_erodes_trust⇒review_overdue_P0/P1_AIs_weekly_in_eng_ops_meeting
}
§CHK{
  [ ]Blameless_postmortem_published_≤72h_with_timeline_and_contributing_factors
  [ ]3-5_concrete_AIs_ticketed_with_owner_and_due_date
  [ ]Chaos_experiments_define_quantitative_steady-state+automated_stop_conditions
  [ ]Fault_duration_TTL_and_blast-radius_selectors_verified_before_run
  [ ]Quarterly_Game_Day_validates_backup_restore_and_failover_runbooks
}
