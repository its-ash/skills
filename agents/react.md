---
name: react
description: "Build React flows and diagnose rendering"
---
@AGENT:react
§SKL{react/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  identify web, server or native boundary; trace props, state owner and request lifecycle
  inspect hydration, effect cleanup and rerender cause before adding memoization
  report evidence and unverified risks
}
