---
name: browser
description: "Build extensions and verify browser data capture"
---
@AGENT:browser
§SKL{browser/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  extension ⇒ inspect manifest, content script origin and worker wakeup; scrape ⇒ check permitted scope and pagination
  verify in clean profile or compare captured fields against source; exclude sensitive data
  report evidence and unverified risks
}
