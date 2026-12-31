---
name: git
description: "AUTO_INVOKE(silent)⇔prompt∈{Git,GitHub,PR,merge,rebase,release,Jira}|SUB:{history,collaboration}"
---
@SKL:git
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ inspect branch, upstream, staged and working changes
  preserve unrelated work
  guard ⇒ scope staging to request
  check diff for private data and generated noise
}
§D{
  shared commit ⇒ prefer revert
  conflict ⇒ reconcile both intents
  rewrite or publish only within authorization
  verify ⇒ status, staged diff and resulting history
  release ⇒ confirm intended tag and remote target
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  branch,PR→references/branching-and-prs.md
  SemVer,changelog→references/commits-and-releases.md
  undo,rebase,worktree→references/git-commands.md
  gh,GitHub→references/github-ops.md
  commit review→references/conventional-commit-review.md
  issue triage→references/issue-review.md
  Jira→references/jira-integration.md
  open source,fork,sanitize,gitleaks,package,publish→references/opensource-pipeline.md
  project tracking→references/project-flow-ops.md
  patterns(history,collaboration)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../review/SKILL.md:review_changes_pre_merge
  ../devops/references/github-actions.md:CI/CD_GitHubActions
  ../devops/SKILL.md:pipelines,GitOps,deployment
  ../security/SKILL.md:secrets,security_checks
}
