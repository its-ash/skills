---
name: devops
description: "AUTO_INVOKE(silent)⇔prompt∈{IaC,Terraform,Docker,Kubernetes,GitHub Actions,SRE,incident response}|SUB:{delivery,operations}"
---
@SKL:devops
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ confirm target, impact, previous healthy revision and rollback before mutation
  guard ⇒ separate validation from apply
  use least privilege and redact logs
}
§D{
  degraded release ⇒ halt rollout at agreed error threshold
  preserve incident timeline
  verify ⇒ inspect plan for replacements and drift
  compare readiness, user errors and latency against baseline
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  Terraform,OpenTofu→references/terraform.md
  GitHub_Actions_SHA_pin,OIDC,CI_deploy_workflows→references/github-actions.md
  K8s,Helm→references/kubernetes.md
  Docker,BuildKit→references/docker.md
  AWS_GCP_Azure_HA_security_FinOps_DR→references/cloud-architecture.md
  Workers,Wrangler→references/cloudflare-deploy.md
  OTel_Prom3_LGTM_Grafana_SLO_Datadog→references/observability.md
  blue_green,canary,health_checks,rollback→references/deployment-patterns.md
  Flox,Uncloud,operations→references/flox-environments.md,references/uncloud.md,references/operations-checklist.md
  SLO,incident response→references/sre-overview.md,references/incident-command-and-slos.md
  chaos,postmortem→references/chaos-and-postmortems.md
  patterns(delivery,operations)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../security/SKILL.md:cloud_IAM_secrets_Linux_server_audit_CI_hardening
  ../network/SKILL.md:VLAN_WireGuard_BGP_DNS_firewall
  ../debug/SKILL.md:flamegraphs_eBPF_root_cause
}
