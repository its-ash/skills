---
name: rust
description: "AUTO_INVOKE(silent)⇔prompt∈{Rust,Cargo,ownership,Tokio,clippy}|SUB:{lifetimes,async}"
---
@SKL:rust
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ honor workspace edition, MSRV and feature flags
  express invariants in types
  guard ⇒ borrow by default
  return contextual Result for recoverable errors
  document unsafe invariants
}
§D{
  async contention ⇒ shorten lock scope before await
  cancellation ⇒ preserve consistent state
  verify ⇒ cargo fmt --check, clippy and affected cargo test with supported features
  verify error and drop paths
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  borrowing,async→references/idioms.md
  cargo test,fuzz→references/rust-testing.md
  patterns(lifetimes,async)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../debug/SKILL.md:panics,test_fail,race_cond
  ../security/SKILL.md:in_val,secrets,dep_audit
  ../backend/SKILL.md:rust_svc_API_design
  ../devops/references/docker.md:rust_multi_stage_build
}
