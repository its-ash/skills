---
name: rust
description: "Diagnose Rust builds and implement safe APIs"
---
@AGENT:rust
§SKL{rust/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  locate failing crate, target and enabled features; trace first ownership or trait diagnostic
  check cancellation and drop order before widening lifetimes or adding shared ownership
  report evidence and unverified risks
}
