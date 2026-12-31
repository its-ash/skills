---
name: architect
description: "AUTO_INVOKE(silent)⇔prompt∈{system design,ADR,DDD,CQRS,C4,module boundaries}|SUB:{architecture,tradeoffs}"
---
@SKL:architect
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ map callers, owners, dependencies and change constraints before choosing a boundary
  guard ⇒ compare simplest viable options on coupling, failure isolation and operating cost
}
§D{
  breaking contract ⇒ stage compatible readers before writers
  specify rollback point
  verify ⇒ trace one request across boundaries
  check cycles and record decision, rejected option and revisit trigger
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  DDD,outbox,monolith→references/patterns-and-ddd.md
  scale,Temporal,CRDT→references/distributed-systems-scale.md
  ADR,MADR→references/architecture-decision-records.md
  ports,adapters→references/hexagonal-architecture.md
  ArchUnit,C4,arc42→references/fitness-and-c4.md
  SDD,acceptance→references/intent-driven-development.md
  ownership,AGENTS.md→references/module-governance.md
  REGRESSION.md→references/module-regression.md
  patterns(architecture,tradeoffs)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../refactor/SKILL.md:naming,fn_design,deslop
  ../review/SKILL.md:review_Δ_pre_merge,change_impact
  ../devops/references/cloud-architecture.md:cloud_svc_design(AWS,Azure,GCP)
  ../database/SKILL.md:data_layer,schema_modeling,migrations
  ../documentation/SKILL.md:living_docs,glossaries,decision_logs
  ../product/SKILL.md:capability_plans_pre_arch
  ../backend/SKILL.md:APIs,svcs,messaging,resilience
  ../testing/SKILL.md:test_design_from_AC,regression
}
