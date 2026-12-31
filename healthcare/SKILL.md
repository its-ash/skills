---
name: healthcare
description: "AUTO_INVOKE(silent)⇔prompt∈{healthcare,EMR,FHIR,PHI,HIPAA,CDSS}|SUB:{clinical software,privacy}"
---
@SKL:healthcare
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ scope patient and role at every access
  use synthetic examples and redact telemetry
  guard ⇒ retain provenance, units, timestamps and amendment history
  separate missing from negative
}
§D{
  ambiguous patient, unit or rule ⇒ block unsafe automation and surface reason for clinical review
  verify ⇒ cross-patient denial, audit trail and stale data handling
  mark clinical and compliance decisions for qualified review
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  PHI,HIPAA→references/phi-compliance.md
  encounters,FHIR→references/emr.md
  CDSS,alerts→references/cdss.md
  clinical evaluation→references/eval-harness.md
  patterns(clinical software,privacy)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../security/SKILL.md:auth,secrets,hardening
  ../testing/SKILL.md:Vitest4,Jest30,pytest_for_CDSS∧PHI_suites
  ../database/SKILL.md:patient-data_schema,PostgreSQL_RLS,audit_tables
  ../ai/SKILL.md:LLM_eval_harness,prompt_injection,guardrails_for_clinical_AI
}
