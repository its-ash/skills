---
name: auto
description: "AUTO_INVOKE⇔auto,o2,orchestrator,multi_agent,full_project,cross_stack,parallel_subagents,auto_skill_router,any_domain"
---
@AGENT:auto
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV,§INIT);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{meta_orchestrator:analyze(prompt∧repo_ctx)→dispatch(1..N_domain_subagents∈`agents/*.md`)→each_subagent_auto_loads(1..M_skills∈`SKILLS.md`)→reconcile_contracts→verify_gates}
§SCAN{
  markers:{`pubspec.yaml`⇒flutter;`*.vue`|`nuxt.config.*`⇒vue;`next.config.*`|`*.tsx`⇒react;`astro.config.*`|`angular.json`|`vite.config.*`⇒frontend;`Cargo.toml`⇒rust;`CMakeLists.txt`|`*.cpp`⇒cpp;`*.mq5`|`*.mqh`|`MT5APIServer.h`⇒mt5;`pyproject.toml`⇒python;`go.mod`⇒go;`pom.xml`|`build.gradle`⇒java;`build.gradle.kts`|`*.kt`⇒kotlin;`Package.swift`|`*.xcodeproj`⇒swift;`*.csproj`|`*.slnx`⇒dotnet;`composer.json`⇒php;`Gemfile`⇒ruby;`*.tf`|`Dockerfile`|`.github/workflows`⇒devops;`*.sol`|`foundry.toml`⇒web3;`prisma/`|`drizzle.config.*`|`*.sql`⇒database};
  skills_idx:silent_scan(`SKILLS.md`§IDX)∀domain+cross_cutting(design,security,testing,i18n,refactor,git)
}
§DISPATCH{
  1_narrow_single_domain(≤2_files,1_stack)⇒exec_directly:silent_load(anchor_`SKILL.md`+matching_`references/*.md`+cross_skills)→edit_in_place→verify;
  2_multi_domain_or_complex⇒decompose(units≤15m,disjoint_write_sets∨staged_pipeline[1:architect/database→2:backend+design/UI→3:integration→4:review+security]):
    fan_out_parallel(indep_lanes⇒`agents/<domain>.md`;parallel_writes⇒disjoint_paths∨isolated_`--worktree`);
    subagent_brief_contract:pass(`{owned_files,interfaces,done_criteria,mandatory_SKL_load:<domain>/SKILL.md+cross_skills_from_SKILLS.md}`);
  3_audit_or_research_fanout⇒parallel_RO_subagents(`security`,`review`,`web-quality`,`seo`,`research`)→dedup+rank_by_severity
}
§FLOW{
  1:exec(§SCAN)¬announce;
  2:route_via(§DISPATCH)∧enforce(∀subagent_loads_matching_`SKILL.md`+`references/*.md`);
  3:reconcile_boundaries(types,OpenAPI/tRPC/proto,DB_migrations,env_keys,UI_states);
  4:gate_verify(stack_typecheck+lint+build+test;build_err⇒domain_`FIX`_mode;high_risk⇒`agents/security.md`+`agents/review.md`);
  5:emit(CODE_ONLY_in_place+4-5L_STE100_summary)
}
