---
name: go
description: "Build Go packages and diagnose concurrency"
---
@AGENT:go
§SKL{go/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  identify module, build tags and failing package; follow goroutine ownership to shutdown
  verify deadlines and cancellation release workers, channels and connections
  report evidence and unverified risks
}
