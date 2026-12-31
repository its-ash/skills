@REF:implementation
@PARENT:[refactor](../SKILL.md)
§SCOPE{optional patterns for behavior preservation and cleanup; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  ∀fn∨cls⇒1_resp(SRP)∧1_abstraction_level∧deep_module(simple_API_hiding_real_logic)¬shallow_pass_through;
  KISS(simplest_working)∧YAGNI(¬speculative_abstraction∨unused_flags)∧DRY(extract_at_3rd_real_dup¬one_off);
  complexity:cognitive≤15∧nesting≤2(guard_clauses∧early_returns)∧args≤3(else→options_obj)∧¬unexpected_input_mutation;
  fn_size:cohesive(typical≤30L;split_on_complexity∨multi_resp,¬micro_split_into_trivial_wrappers);
  naming:{fn:verb+noun(getUserById),bool:question(isActive,hasAccess,canEdit),const:SCREAMING_SNAKE}∧needs_cmt⇒rename;
  magic_numbers→named_consts∧colocate_related_code∧compose_small_pure_fns;
  errors:preserve_cause(new Error(msg,{cause:e})|raise...from e|fmt.Errorf("%w",err))∧¬swallow∧¬log_and_rethrow;
  touched_code⇒leave_cleaner_than_found∧¬drive_by_refactors_outside_task_scope;
  pre_edit(file)⇒map({importers,imports,covering_tests,is_shared})∧update_∀_dependents_same_task;
  safe_refactor(legacy|hotspot)⇒characterization_tests_first→text_plan(extracts+dataflow)→small_verified_steps;
  dead_code:prune_orphaned({files,exports,imports,deps})_via_proj_tools(knip|ruff|vulture|golangci-lint|clippy);
  style_guard:match_local_conventions∧keep_instruction_files(AGENTS.md|CLAUDE.md)≤150-200L(¬prose_style_guides;enforce_via_linter);
  post_Δ⇒deslop(git diff <base>...HEAD):strip({excess_cmts,overchecks,any_casts,inline_imports,shallow_wrappers,dead_code,style_drift});
  code_health(opt_in_MCP):pre_edit(code_health_review)→post_edit(code_health_score≥baseline)→pre_commit(pre_commit_code_health_safeguard);
  pre_done⇒run_project_native({fmt_check,lint,typecheck,dead_code?,test})∧fix_all_before_reporting;
}
§D{
  helper_wraps_1_liner⇒inline¬shallow_wrapper;
  2_obj_types_to_build⇒direct_instantiation¬factory;
  utils_file_with_1_fn⇒colocate_where_used¬catch_all_utils_mod;
  god_fn∨cognitive_complexity>15⇒split_by_resp¬add(flags∨params);
  deep_if_nesting⇒guard_clauses¬else_chains;
  obvious_or_diff_narrating_cmt⇒delete¬cmt_WHAT(cmt_WHY_only);
  type_err⇒fix_type∨narrow(unknown)¬(as any∨cast(Any,...)∨# type: ignore);
  mechanical_style_rule⇒linter_config(Biome|Oxlint|ESLint10|Ruff|golangci-lint)¬AGENTS.md_prose;
  legacy_hotspot_score<5⇒minimal_scoped_diff+characterization_tests¬broad_rewrite;
  req_unclear⇒ask_1_blocking_Q¬(assume∧build);
}
