---
name: security
description: "AUTO_INVOKE(silent)⇔prompt∈{AppSec,threat model,authz,OAuth,OWASP,security audit}|SUB:{defense,privacy}"
---
@SKL:security
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ identify assets, principals, trust boundaries and authorized scope
  audits read-only
  guard ⇒ deny by default
  enforce resource permissions server-side and redact diagnostics
}
§D{
  expired session ⇒ safe reauthentication without leaking private state
  incident ⇒ preserve sanitized evidence
  verify ⇒ allowed and denied cases with isolated fixtures
  report control, evidence, impact and remediation
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  auth,validation→references/secure-patterns.md
  OWASP_2025,ASVS_5,API_Top10_checklists→references/review-checklist.md
  pentest,Burp,Caido,ZAP,nuclei_v3(+subguides)→references/web-vulnerability-testing.md
  privacy,cloud controls→references/data-privacy-compliance.md,references/cloud-infrastructure-security.md,references/security-bounty-hunter.md
  source audit→references/codebase-audit-pipeline.md,references/unit-and-diff-review.md
  threat model,phased audit→references/six-phase-audit.md,references/threat-model-and-defaults.md
  risk categories→references/attack-classes-core.md,references/attack-classes-systems.md,references/attack-classes-cloud-ai-supply.md
  Linux,logs,OCSF→references/linux-server-audit.md,references/telemetry-and-scanners.md,references/ocsf_finding_template.json
  server_collect_&_log_compress_scripts→scripts/collect_server_audit.sh,scripts/compress_logs.py
  patterns(defense,privacy)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../web3/SKILL.md:Solidity_DeFi_smart_contract_security
  ../devops/SKILL.md:K8s_Terraform_CI_OIDC_SRE_containment
  ../ai/references/agent-security-hardening.md:OWASP_ASI_MCP_sandbox_prompt_injection
}
