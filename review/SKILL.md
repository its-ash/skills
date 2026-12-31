---
name: review
description: "AUTO_INVOKE(silent)⇔prompt∈{code review,PR review,change impact,regression risk}|SUB:{diff,readiness}"
---
@SKL:review
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ read requested diff with callers and existing guarantees
  review only unless fixes requested
  guard ⇒ trace changed behavior through error, permission, concurrency and compatibility paths
}
§D{
  issue ⇒ show location, trigger, user impact and minimal remedy
  uncertain risk ⇒ state missing evidence
  verify ⇒ rank actionable findings by severity and deduplicate root causes
  report checks run and residual gaps
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  diff,readiness→references/review-checklist.md
  comments,SARIF→references/review-output.md
  review replies→references/code-review-feedback.md
  UI interaction→references/click-path-audit.md
  blast radius→references/change-impact.md
  pre-PR checks→references/verification-loop.md
  patterns(diff,readiness)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../security/SKILL.md:OWASP_2025,ASVS_5,secrets,auth,injection,supply_chain
  ../testing/SKILL.md:judge,write_missing_tests
  ../debug/SKILL.md:root_cause_confirmed_bug
  ../refactor/SKILL.md:naming,fn_design,deslop_AI_diff
  ../git/SKILL.md:stacked_PRs,gh_CLI,commits,branch_ops
  ../architect/SKILL.md:ADRs,bounded_contexts,module_regression
}
