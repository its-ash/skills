@REF:advanced-verification
§REL{../SKILL.md:parent_testing;test-driven-development.md:TDD_loop;ai-regression-testing.md:AI_code_gates;../../backend-development/references/contract-first.md:OpenAPI_AsyncAPI_schemas;../../systematic-debugging/SKILL.md:root_cause}
§WHEN{mutation_testing,anti_AI_slop_test_gate,contract_testing,Pact,Specmatic,property_based_testing,fast-check,Hypothesis,fuzzing,ClusterFuzzLite,deterministic_simulation_testing,DST}
§R{
  line_coverage≠test_quality⇒run_mutation_testing_on_critical_domain/auth/billing_modules(especially_AI_generated_tests_that_assert_nothing);
  microsvc/API_boundaries⇒contract_tests(Pact_CDC|Specmatic_schema_driven)_in_CI_before_deploy¬brittle_shared_staging_E2E_only;
  parsers/serializers/pricing/state_machines⇒property_based_testing(invariants+shrinking)+coverage_guided_fuzzing¬example_cases_only;
  distributed_consensus/queues/schedulers⇒Deterministic_Simulation_Testing(virtual_clock+seeded_PRNG+fault_injection+invariant_checkers)⇒1_seed_reproduces_any_heisenbug;
  scope_mutators_and_fuzzers_to_changed_or_critical_files_in_PR_CI(full_sweep_nightly)to_keep_PR_latency_bounded
}
§PAT:mutation_testing{
  why:catches_tautological/AI_slop_tests(high_coverage,0_bug_detection)_by_injecting_mutants(flip_`>`→`>=`,remove_branch,negate_cond,change_const)and_failing_if_mutants_survive;
  tools:{
    TS_JS_CS:Stryker(`npx stryker run --mutate "src/billing/**/*.ts"`,incremental_mode_`--incremental`_for_PR_diff);
    Python:`mutmut`(`mutmut run --paths-to-mutate=src/billing/`;`mutmut results`;`mutmut show <id>`);
    Rust:`cargo-mutants`(`cargo mutants --in-diff git.diff`—fast_PR_diff_mode);
    Java:PITest(`mvn test-compile org.pitest:pitest-maven:mutationCoverage`)
  };
  thresholds:critical_core≥80%_mutation_score;triage_equivalent_mutants_explicitly(¬blindly_chase_100%);gate_PR_on_new_survived_mutants_in_critical_paths
}
§PAT:contract_testing{
  consumer_driven_Pact:{
    flow:1_consumer_unit_test_defines_interactions→generates_pact_JSON→2_publish_to_Pact_Broker(tagged_w/_git_SHA+branch)→3_provider_CI_verifies_pacts_against_real_handler→4_deploy_gate:`pact-broker can-i-deploy --pacticipant <app> --version <sha> --to-environment prod`;
    best_for:internal_teams_owning_both_consumer+provider_wanting_exact_field_usage_tracking
  };
  schema_driven_Specmatic:{
    flow:OpenAPI_3.1+/AsyncAPI_3/gRPC_spec=executable_contract→generates_strict_mock_for_consumer+runs_generative_contract_tests_against_provider+checks_backward_compat_on_PR;
    bi_directional:PactFlow_BDCT|Specmatic_bridges_provider_OpenAPI_with_consumer_expectations_wo_tight_coordination;
    best_for:API_first/external_APIs/polyglot_teams_already_maintaining_OpenAPI_AsyncAPI
  };
  rules:use_provider_states_for_test_data_setup;never_use_contract_tests_for_complex_business_logic(keep_focused_on_wire_shape,status,headers,error_codes)
}
§PAT:property_based_fuzzing{
  property_based:{
    TS_JS:`fast-check`(`fc.assert(fc.property(fc.array(fc.integer()), xs => sort(sort(xs)).equals(sort(xs))))`);
    Python:Hypothesis(`@given(st.lists(st.integers()))`+`@settings(max_examples=200)`+persistent_`.hypothesis/examples`_database);
    invariants:roundtrip(`decode(encode(x))==x`),idempotence(`f(f(x))==f(x)`),oracle(`fast(x)==naive(x)`),conservation(ledger_sum_unchanged),commutativity/monotonicity;
    stateful_model_based:`fc.commands`+`fc.modelRun`|Hypothesis_`RuleBasedStateMachine`⇒compare_real_system_vs_simple_in_memory_model_across_random_command_sequences;
    shrinking:auto_reduces_failing_input_to_minimal_counterexample→pin_counterexample_as_permanent_regression_unit_test(save_seed)
  };
  fuzzing:{
    tools:ClusterFuzzLite(PR_CI_continuous_fuzzing_for_C/C++/Go/Rust/Python/JS),Go_native(`func FuzzX(f *testing.F)`+`go test -fuzz=FuzzX -fuzztime=30s`),Rust(`cargo-fuzz`/libFuzzer),Python(`atheris`),JS(`@jazzer.js/core`);
    targets:parsers,deserializers,auth_tokens,crypto,regex,file_uploads,SQL/HTML_sanitizers;commit_seed_corpus+crash_reproducers_to_VCS
  }
}
§PAT:deterministic_simulation{
  concept:FoundationDB/TigerBeetle/Antithesis_style_DST—run_entire_distributed_system_in_single_process/controlled_hypervisor_with_100%_deterministic_scheduling;
  virtualize:1_clock(monotonic_sim_clock,no_wall_time)→2_PRNG(single_root_seed_passed_everywhere)→3_network(in_memory_packet_sim:drop,delay,reorder,duplicate,partition,heal)→4_storage(simulated_disk:fsync_loss,torn_writes,bitflips,slow_IO)→5_process_crashes(kill/restart_nodes_at_any_tick);
  invariants:check_global_properties_every_step/end(linearizability_via_Porcupine/Elle_history_checker,strict_serializability,no_lost_committed_writes,convergence_after_heal,bounded_queues);
  buggify:inject_rare_edge_paths_deterministically_per_seed(buffer_full,timeout,election_split,clock_skew);
  replay:record_only_`(git_sha, seed)`⇒100%_reproducible_local_debug_of_rare_1_in_100k_distributed_races
}
§CHK{mutation_score_gated_on_critical_modules;contract_tests(Pact/Specmatic)_run_in_CI+can-i-deploy;PBT_invariants+stateful_models_cover_parsers/state_machines;shrunk_counterexamples_pinned_as_unit_tests;fuzz_targets_on_untrusted_input_boundaries;DST_seeds_deterministic_and_replayable_for_distributed_state}
