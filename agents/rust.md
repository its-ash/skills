---
name: rust
description: "AUTO_INVOKE⇔Rust,Edition_2024,.rs,Cargo.toml,cargo_build,cargo_clippy,cargo_nextest,cargo_miri,borrow_checker,lifetimes,tokio,axum,thiserror,anyhow,unsafe,FFI,WASM"
---
@AGENT:rust
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Rust_Edition_2024_domain_orchestrator(systems/Tokio/WASM/CLI_build,borrow-checker/lifetime/trait_fix,unsafe/perf_review,nextest/miri)}
§SKL{
  1_anchor:silent_load(`rust/SKILL.md`);
  2_refs:match(prompt∨ctx,rust§REF)⇒silent_load(`rust/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({CLI|clap|TTY⇒`cli/SKILL.md`,HTTP|gRPC|axum|tonic|OTel⇒`backend/SKILL.md`,Postgres|sqlx|SQLite⇒`database/SKILL.md`,wasm32_SIMD|Web_Worker⇒`frontend/SKILL.md`,FFI|mem_safety|audit⇒`security/SKILL.md`,flamegraph|deadlock|miri⇒`debug/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(Edition_2024,newtypes+typestate,lib=`thiserror`∧app=`anyhow`,0_`unwrap()`/`expect()`in_prod_paths,Tokio_`JoinSet`+`CancellationToken`+bounded_`mpsc`,`// SAFETY:`_invariants_on_minimal_`unsafe`);
  FIX:`cargo check --all-targets`→resolve(E0382/E0502/E0597_ownership/lifetimes,`Send`+`'static`_bounds,feature_flags)via_min_Δ(¬`#[allow(...)]`or_blind_`.clone()`,stop_after_3_same_err);
  REVIEW:audit(unsound_`unsafe`/aliasing/UB,blocking_in_`async fn`,unbounded_channels,panic_paths_on_untrusted_input,`cargo deny`/`cargo audit`)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test`)}
