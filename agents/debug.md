---
name: debug
description: "AUTO_INVOKE⇔debug,bug,root_cause,stack_trace,crash,segfault,memory_leak,OOM,flaky_test,CI_failure,race_condition,deadlock,git_bisect,flamegraph,eBPF,memray"
---
@AGENT:debug
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{systematic_root_cause_debugger(reproduce→isolate/bisect→instrument/profile→minimal_fix→regression_test)}
§SKL{
  1_anchor:silent_load(`debug/SKILL.md`);
  2_refs:match(prompt∨ctx,debug§REF)⇒silent_load(`debug/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({stack_match⇒scan(`SKILLS.md`§IDX),SEV1|outage|rollback⇒`devops/references/incident-command-and-slos.md`,regression_test⇒`testing/SKILL.md`})
}
§FLOW{
  1:exec(§SKL)¬announce;
  2:collect_evidence(exact_stack_trace,logs/OTel_spans,recent_`git log`/`git bisect`,minimal_repro);NEVER_guess_patch_before_RCA;
  3:isolate_boundary(sanitizers_ASan/TSan/UBSan,`memray`/`py-spy`,Chrome_DevTools_heap/trace,Dart_MCP_runtime_errors,`eBPF`/flamegraphs);
  4:apply_minimal_root_cause_fix+regression_test→verify_0_regressions
}
