---
name: debug
description: "AUTO_INVOKE(silent)⇔prompt∈{debug,stack trace,crash,race,flaky CI,memory leak}|SUB:{diagnostics,reproduction}"
---
@SKL:debug
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ capture expected vs actual, versions, smallest input and first failing boundary
  guard ⇒ rank hypotheses
  vary one factor per run and preserve redacted evidence
}
§D{
  intermittent ⇒ record seed, schedule and failure rate
  missing repro ⇒ identify discriminating probe
  verify ⇒ repeat original failure and adjacent success case after minimal fix
  distinguish observed cause from inference
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  bisect,flaky,repro→references/techniques.md
  profilers,sanitizers,traces→references/runtime-diagnostics.md
  patterns(diagnostics,reproduction)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../testing/SKILL.md:write_failing_regression_test
  ../devops/references/observability.md:prod(logs,metrics,traces,OTel)
  ../web-quality/references/performance.md:DevTools_traces_web_slowness
  ../review/SKILL.md:review_fix_before_merge
  ../ai/SKILL.md:debug_failed_agent_runs
  ../git/SKILL.md:git_history_bisect_revert
}
