---
name: testing
description: "AUTO_INVOKE(silent)⇔prompt∈{unit tests,TDD,Vitest,Jest,pytest,Playwright,MSW,coverage}|SUB:{behavior,regression}"
---
@SKL:testing
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ translate acceptance criteria into observable assertions at cheapest reliable boundary
  guard ⇒ isolate time, randomness, network and state
  prefer accessible selectors and condition waits
}
§D{
  regression ⇒ demonstrate failure before fix when possible
  flaky ⇒ capture seed and trace before retry
  verify ⇒ run focused cases then impacted suite
  check boundary, failure and recovery
  report skipped cases
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  Jest,pytest→references/jest-pytest-patterns.md
  TDD→references/test-driven-development.md
  Playwright→references/playwright.md
  RTL,MSW→references/react-testing.md
  LLM evals→references/ai-regression-testing.md
  team workflow→references/test-collaboration.md
  browser QA→references/browser-qa.md
  advanced checks→references/advanced-verification.md
  patterns(behavior,regression)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../python/SKILL.md:pytest_deep_dive_via_python-testing
  ../typescript/SKILL.md:TS_types,config,expectTypeOf
  ../typescript/references/javascript.md:core_JS(closures,event_loop)
  ../debug/SKILL.md:root_cause(failing∨flaky_tests)
  ../refactor/SKILL.md:naming,structure_in_tests
}
