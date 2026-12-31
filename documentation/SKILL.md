---
name: documentation
description: "AUTO_INVOKE(silent)⇔prompt∈{developer docs,README,AGENTS.md,CodeTour,ADR,docs drift}|SUB:{onboarding,maintenance}"
---
@SKL:documentation
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ locate canonical source and reader goal
  verify claims against code and pinned versions
  guard ⇒ document prerequisites, shortest working path, expected output and recovery
}
§D{
  changed command ⇒ update affected examples and links
  ambiguous behavior ⇒ mark gap with source location
  verify ⇒ check links and safe commands from documented working directory
  distinguish observed behavior from intended contract
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  AGENTS.md,doc ownership→references/living-docs-governance.md
  Vale,links,llms.txt→references/docs-as-code.md
  repo onboarding→references/codebase-onboarding.md
  CodeTour→references/code-tour.md
  glossary,ADR→references/context-and-decisions.md
  lessons→references/growth-log.md
  ADR_format,lifecycle→../architect/references/architecture-decision-records.md
  module_local_harness,lifecycle_records→../architect/references/module-governance.md
  patterns(onboarding,maintenance)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../architect/SKILL.md:ADRs,module_governance,regression_ledgers
  ../review/SKILL.md:flag_arch_Δ_without_docs_or_ADRs
  ../refactor/SKILL.md:naming,structure_convs_to_record
  ../ai/SKILL.md:context_eng,hooks,MCP_docs,harness_design
}
