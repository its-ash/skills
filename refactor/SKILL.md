---
name: refactor
description: "AUTO_INVOKE(silent)⇔prompt∈{refactor,dead code,duplication,complexity,deslop}|SUB:{behavior preservation,cleanup}"
---
@SKL:refactor
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ trace public entry points, consumers, side effects and existing checks before editing
  guard ⇒ make one reversible structural change at a time
  preserve errors, ordering and serialization
}
§D{
  apparently unused export ⇒ check reflection, dynamic loading and external consumers before deletion
  verify ⇒ compare observable results and public signatures before and after
  separate behavior changes from cleanup
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  AI cleanup→references/deslop.md
  complexity,naming→references/coding-standards.md
  legacy conventions→references/inherit-legacy-style.md
  CodeScene→references/codehealth-mcp.md
  patterns(behavior preservation,cleanup)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../review/SKILL.md:correctness,sec,PR_readiness_review
  ../architect/SKILL.md:module_boundaries,patterns,ADRs
  ../typescript/SKILL.md:TS7_types,strict_tsconfig,Zod_v4,JS_TS_tooling
  ../testing/SKILL.md:characterization_tests,Vitest,Jest,pytest
  ../debug/SKILL.md:root_cause,bugs,test_failures
}
