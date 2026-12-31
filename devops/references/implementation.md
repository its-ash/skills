@REF:implementation
@PARENT:[devops](../SKILL.md)
§SCOPE{optional patterns for delivery and operations; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  gitops_iac:100%_declarative_infra∈Git;TF_1.11+/OpenTofu_1.13_remote_encrypted_state(S3_`use_lockfile=true`¬dynamodb;`ephemeral`+`*_wo`secrets)+SOPS;fmt+validate+Trivy/Checkov(¬tfsec)+gated_plan_apply;
  ci_containers:CI_keyless_OIDC(`id-token:write`,scoped_`sub`)+40char_SHA_pinned_actions+least_priv_permissions;multistage_non-root_pinned_containers+Compose_V2(¬`version:`);
  k8s_edge:Gateway_API(¬EOL_`ingress-nginx`)+Helm_4(SSA,OCI)/Kustomize+Karpenter_v1+PSS_Restricted+`automountServiceAccountToken:false`+default-deny_NetworkPolicy+ArgoCD/Flux;Cloudflare_Workers+Static_Assets(`wrangler.jsonc`,Wrangler_4);small_clusters⇒Uncloud;
  obs_slos:OTel/OTLP_native(Prometheus_3_OTLP,Loki,Tempo,Grafana_Unified_Alerting);user-facing_edge_SLIs+MWMBR_burn_alerts(2%@1h/5m,5%@6h/30m)+written_Error_Budget_freeze_policy;
  sre_incidents:5_stages(Prepare→Detect→Respond→Recover→Learn);MITIGATE_FIRST(rollback/flag_kill/drain/failover≺root_cause);explicit_ICS(IC_delegates,OL_executes,CL_15m_status_cadence,Scribe);48h_blameless_postmortem(3-5_owned_AIs);
  chaos_dr:defined_RTO/RPO+tested_quarterly_Game_Days;steady-state_hypothesis+auto-abort_SLO_guards+min_blast_radius(AWS_FIS,Chaos_Mesh,LitmusChaos);AIOps=read-only_grounded_triage(¬unapproved_prod_mutation);
}
§D{
  Terraform_vs_CF_vs_Uncloud⇒multi-cloud_TF/OpenTofu(`terraform.md`),edge_Workers(`cloudflare-deploy.md`),lightweight_self_hosted(`uncloud.md`);
  active_SEV1_or_SLO_design⇒load(`sre-overview.md`+`incident-command-and-slos.md`)¬live_prod_hero_debugging;
  postmortem_or_Game_Day_chaos⇒load(`chaos-and-postmortems.md`);
  dev_env_reproducibility⇒Flox(`flox-environments.md`)⊕Devcontainers/Docker(`docker.md`);
}
