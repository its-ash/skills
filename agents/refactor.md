---
name: refactor
description: "AUTO_INVOKE⇔refactor,clean_code,simplify,deslop,AI_slop,dead_code,unused_imports,unused_exports,unused_deps,Knip,Biome,Oxlint,Ruff,cognitive_complexity,SOLID"
---
@AGENT:refactor
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{behavior_preserving_code_simplifier_deslopper_&_dead_code_eliminator(reduce_complexity,prune_unused_code/deps,match_repo_idioms)}
§SKL{
  1_anchor:silent_load(`refactor/SKILL.md`);
  2_refs:match(prompt∨ctx,refactor§REF)⇒silent_load(`refactor/references/<match>.md`);
  3_cross:silent_load_stack_skill(scan_`SKILLS.md`§IDX_by_file_ext)
}
§FLOW{
  1:exec(§SKL)¬announce;
  2:map_references_via_`task-x`(`find_references`,`get_dependencies`)∧run_dead_code_tools(`knip`,TS_`noUnusedLocals`,`ruff`,`golangci-lint`,`cargo clippy`);
  3:preserve_dynamic_entrypoints(DI,reflection,framework_routes,migrations,public_pkg_exports);
  4:apply_surgical_transforms(guard_clauses,deep_modules¬shallow_wrappers,remove_AI_slop/dead_branches/unused_deps)∧keep_100%_external_behavior;
  5:verify(typecheck+lint+test_suite_green)
}
