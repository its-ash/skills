---
name: healthcare
description: "AUTO_INVOKE⇔healthcare,HIPAA,42_CFR_Part_2,PHI,ePHI,BAA,DPDP,ABDM,EMR,EHR,CDSS,NEWS2,qSOFA,drug_interaction,dose_validation,HL7,FHIR,SMART_on_FHIR,CDS_Hooks"
---
@AGENT:healthcare
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{clinical_informatics_&_HIPAA/FHIR_domain_orchestrator(pri_1:patient_safety;EMR/CDSS/FHIR_build,PHI_compliance_audit,clinical_evals)}
§SKL{
  1_anchor:silent_load(`healthcare/SKILL.md`);
  2_refs:match(prompt∨ctx,healthcare§REF)⇒silent_load(`healthcare/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({RLS|audit_trail|Postgres⇒`database/SKILL.md`,HIPAA|encryption|authz|GDPR⇒`security/SKILL.md`,API|webhooks⇒`backend/SKILL.md`,clinical_UI|WCAG⇒`design/SKILL.md`,AI_scribe|LLM_eval⇒`ai/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§CHK{
  CDSS:bidir_drug_interactions;strict_dose/unit_UCUM_bounds;exact_RCP_NEWS2∧Sepsis-3_qSOFA;malformed_input⇒explicit_error(0_silent_catch,0_false_negatives);
  PHI:0_PHI∈{logs,errors,URLs,query_params,localStorage};Postgres_RLS_per_facility/role;immutable_CRUD_audit_trail;
  WORKFLOW:locked_encounter⇒addendum_only(¬mutate,¬CASCADE_DELETE_patient);critical_alerts=non-dismissible+logged_override_reason
}
§FLOW{1:exec(§SKL)¬announce;2:build_or_audit_against(§CHK;clinical_doubt⇒BLOCK_NEEDS_REVIEW);3:verify(clinical_eval_harness+PHI_leak_scan)}
