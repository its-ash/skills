---
name: php
description: "Build PHP applications and diagnose Laravel requests"
---
@AGENT:php
§SKL{php/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  trace route middleware, policy, request validation, model and queued jobs
  verify response and stored state for denied, valid and repeated requests
  report evidence and unverified risks
}
