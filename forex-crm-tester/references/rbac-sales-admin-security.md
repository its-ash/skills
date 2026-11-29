@REF:rbac-sales-admin-security
§REL{../SKILL.md:parent+workflow;trader-funding-margin.md:KYC+NBP;../../secure-coding/SKILL.md:OWASP_API+RLS+XSS}
§WHEN{Sales,Retention,VoIP_masking,DNC,multi_entity,CySEC,FCA,RBAC,IDOR,BOLA,Maker_Checker,impersonation,2FA,audit_log,pentest}
§R{
  segregation:enforce_RBAC@API+DB_RLS(¬frontend_menu_hiding_only);
  four_eye:irreversible_ops(payout_release,beneficiary_bank/crypto_edit,MT5_leverage/group_change)⇒Maker-Checker(self_approval=HTTP_403);
  voip_privacy:2_way_masking⇒real_client_phone∉{UI_DOM,API_JSON_payloads,CSV/XLSX_exports}_for_Sales_role;
  impersonation:Login_as_Client⇒strict_`client.impersonate`_perm+active_2FA+immutable_forensic_log(start,end,IP,actions)+block_unauth_fund_exec;
  jurisdiction:mandatory_country_to_regime_routing_overrides_broker_pref(CySEC/ESMA_30:1_major_FX,FCA_NBP,risk_warning,bonus_ban)
}
§PAT:SCENARIOS{
  OPS-01(@P0,Sales_Lead_Routing_Cross_Desk_IDOR):Arabic_lead_routing;Agent_A_calls_`GET /api/clients/{agentB_client_id}`;FTD_attribution⇒routes_strictly_to_Arabic_desk;cross_desk_API_returns_403(IDOR_blocked);FTD+time_to_FTD_credits_assigned_RM;
  OPS-02(@P1,VoIP_Two_Way_Masking_DNC):Sales_clicks_to_call,inbound_callback,DNC_flagged_number,export_leads⇒real_phone_absent_from(DOM,JSON,export);virtual_proxy_bridges_both_ways;DNC_blocks_pre_dial;recordings+dispositions_attach_to_client;
  OPS-03(@P2,Retention_Telemetry_Queues):failed_withdrawal|X_days_no_login/no_trade|declining_volume⇒routes_into_Retention_Desk_queue+SLA_track;Sales∧Retention_pools_permission_isolated;
  OPS-04(@P0,Four_Eye_Maker_Checker_Withdrawal):Maker_holds+attaches_PSP_evidence→Maker_tries_self_approve→Support_tries_approve→Checker_approves⇒Maker_self_approve=403;Support_approve=403;Checker_stamps(approver_ID,timestamp,mandatory_reason_code);
  OPS-05(@P0,Beneficiary_Edit_MT5_Leverage_Group):beneficiary_bank/crypto_change;Support_L2_leverage/group_request⇒fresh_KYC+Checker_verify+withdrawal_cooling_off_period;leverage_request_queues_for_Risk_in_MT5_Manager+links_CRM_audit_ID_to_MT5_action;
  OPS-06(@P0,Multi_Entity_Compliance_Routing):CySEC/FCA_resident_attempts_offshore_signup_or_>30:1_leverage_or_restricted_bonus⇒forced_regulated_entity;enforce_30:1_major_FX_cap(CySEC/ESMA),mandatory_NBP,risk_warning_disclosure,jurisdictional_bonus_block;
  OPS-07(@P0,Client_Impersonation_2FA_Audit):staff_without_`client.impersonate`;authorized_staff_with_2FA⇒unauth=403;authorized_requires_2FA+writes_immutable_forensic_log(start/end/IP/actions)+blocks_unauthorized_fund_execution;
  OPS-08(@P0,OWASP_API_Unauth_RLS_Stored_XSS):unauth_`GET /users|/clients|/transactions`;cross_tenant_DB_query;`<script>`/HTML_in_public_signup/ticket⇒unauth=401;cross_tenant_fails@DB_RLS;HTML_strictly_escaped_in_Back_Office_admin_views
}
§CHK{
  every_privileged_ep⇒negative_test(unauth_401,wrong_role_403,cross_desk_IDOR_403,self_approval_403);
  inspect_raw_network_JSON_not_just_visible_UI_for_VoIP_phone_leaks
}
