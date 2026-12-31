---
name: vue
description: "Build Vue flows and troubleshoot Nuxt rendering"
---
@AGENT:vue
§SKL{vue/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  trace props, emits, reactive dependencies and route data; compare SSR payload with hydration
  verify rapid route changes, watcher cleanup and request isolation
  report evidence and unverified risks
}
