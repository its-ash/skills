---
name: web3
description: "Implement wallet flows and review contract integration"
---
@AGENT:web3
§SKL{web3/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  trace chain, token units, caller permissions and expected state transition
  use local simulation for denied, reverted and pending paths; verify displayed amounts against state
  report evidence and unverified risks
}
