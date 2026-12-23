@REF:design/astryx
§SYSTEM{
  pkg:Meta_Astryx(MIT,React_19+,StyleX_authored,150+_a11y_comps,zero_build_plugin_for_consumers);
  install:`npm i @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex && npm i -D @astryxdesign/cli`(or_global:`npm i -g @astryxdesign/cli`);
  themes:7_CSS_var_themes(`neutral`,`butter`,`chocolate`,`matcha`,`stone`,`gothic`,`y2k`);custom_theme=CSS_custom_props(¬wrap/fork_comps);override_w/_`className`(Tailwind|CSS_Modules|plain_CSS);eject_source=`swizzle`;
  project_rule:if_project_has_`astryx-project`_skill_or_Astryx_AGENTS.md_block⇒follow_project_version;if_project_has_core⇒pin_cli_to_exact_core_ver(¬`^`/`~`);existing_non_Astryx_app⇒keep_stack_unless_user_asks;
  workflow:[
    0:`npx @astryxdesign/cli init`(once_pre_UI,writes_agent_docs);
    1:`astryx build "<page idea>"`(names_template+missing_parts);
    2:`astryx template <name> <path>`(scaffold,keep_frame/gap/padding,replace_content;¬from_scratch);
    3:`astryx component <Name>`|`astryx template <Block>`|`astryx docs <topic>`|`astryx search '<q>'`(read_CLI_docs,¬package_files);
    4:pre_deliver_audit(replace_raw_`<div>`/`<span>`,imported_`.css`/`@apply`,hardcoded_`#hex`/`px`→Astryx_comp_or_token)→build_project
  ];
  api_conv:text_via_`label`_prop(Button,Badge,Token,Tab;Text/Heading/Link_use_`children`);booleans=`is*`/`has*`(`isOpen`,`isDisabled`);inputs=`value`+`onChange`;
}
§STATE_TAXONOMY{
  user_states:{
    press:`--color-overlay-pressed`_on_manipulated_surface_only_while_pointer_down/drag(Checkbox/Radio_indicator,Collapsible_row,Link_text,Slider_dragged_thumb,Switch_track+thumb,Tab_surface,SegmentedControl_unselected_item);clear_on_release/cancel;
    disabled:inoperable∧zero_pressed_visual_response;
    selected_wins:SegmentedControl_selected_item_keeps_raised_surface_no_pressed_overlay(lifts_on_touch);
    text_focus:tapped_text_field_shows_focus_at_once(¬fade;2_vs_18_repaints)
  };
  system_states:{
    preserve_context:loading/processing/status_keep_component_geometry(¬CLS);
    non_color:every_semantic_status_pairs_color+icon/label;
    prominence_tiers:persistent_in_flow=muted_quiet;compact/urgent=solid_high_contrast;brief_transient=inverted_overlay;meaning_invariant_across_tiers;
    reflow_&_reduced_motion:supporting_msg+progress_stay_attached;busy_communicates_without_motion
  };
  agentic_states:reuse_user/system_state_language_first_before_inventing_new_treatments;never_expose_hidden_chain_of_thought;distinct_open_surfaces:{thinking/processing,user_visible_rationale,streaming_incomplete,tool_exec_collapsible,awaiting_input_outranks_passive_progress,syncing/synced,inspecting,partial_UI_rendering};
}
§CRAFT_SPECS{
  spatial_hierarchy:local_gap<group_gap<section_gap(survives_squint_test);space+alignment_precede_container/card_walls;preserve_grouping_in_sparse/empty/error/reflow;
  control_rhythm:mixed_fixed+content_sized_controls_share_baseline+apparent_height;outer_size+inner_padding_tuned_together;visual_silhouette≠operable_hit_target(compact_visual_can_keep_generous_target);
  shape_relationships:radius_by_role(inner<control<container<region<pill);nested_curves_concentric(outer-space=inner);accents/state_rings_trace_owning_shape(¬colliding_side_stripes);
  elevation:perceived_depth==actual_layer_order;floating_surfaces_escape_clipping;1_edge_language_leads(defined_edge_OR_soft_shadow,¬both_full_strength);focus/validation_rings≠elevation;
  color_emphasis:fg+bg=1_decision;neutral_roles_distinct(overlay/track/container/element);1_primary_emphasis_per_local_group;hover/press_overlays_compose_over_surface(¬opaque_replace);supporting_text≠disabled_text;
  template_composition:layout_communicates_primary_task_before_reading;1_singular_primary_action;reading+focus_order_preserved_on_reflow;zero_hover_only_discovery;
}
§MOBILE_TYPOGRAPHY{
  base:`M = max(B, 16)`(1rem_prevents_iOS_input_zoom;user_text_size_overrides_without_pin;never_change_root_font_size);
  activate:`width < 1024px`(effective_`lg`_breakpoint);if_`B >= 16`⇒retain_desktop_scale;
  pin_step:(`r <= 1.25`⇒Display1,`a=+6`)|(`1.25 < r < 1.414`⇒Heading2,`a=+2`)|(`r >= 1.414`⇒Heading3,`a=+1`);
  formula:`r_pin = r * (B / M)^(1/a)`;`mobile(k) = round(M * r_pin^k)`(half_up;`/16`_for_rem;roles_above_pin_shrink,below_grow;ex:`B=14,r=1.333,a=2→M=16,r_pin=1.247:body 14→16,h2 25→25,d1 79→60`);
}
§NON_TEXT_CONTRAST{
  rule:WCAG_2.2_1.4.11_3:1_applies_ONLY_to_visual_info_necessary_to_identify_control/state/graphic_meaning_against_adjacent_colors_in_rendered_state(¬between_2_separate_states);
  suppression_test:suppress_treatment_under_review⇒necessary_iff_remaining_presentation_fails_to_identify_control/state;
  independent_cue:sub_3:1_border/fill_allowed_iff_another_visible_cue_meets_threshold(3:1_UI/graphic_or_1.4.3_text);sub_threshold_cues_never_exempt_each_other;
  traps:hidden_accessible_name≠visible_cue;empty_unlabeled_input_needs_3:1_boundary;unchanged_icon_or_label≠selection_cue(selection_needs_check/dot/changed_icon/weight_delta/state_text);review_resting_identity_and_state_separately;
}
§ICONOGRAPHY{
  sizes(at_16px_root,rem_scaled):12px(`xsm`,compact_indicator/sort_arrow)|16px(`sm`,standard_control/disclosure_chevron/list)|20px(`md`,prominent_control/large_icon_btn)|24px(`lg`,display/object);size_by_semantic_role¬available_space;
  outlined_default:start_outlined;filled_ONLY_for:[1:active/on_toggle_state,2:≤12px_recognition_gain(¬16px_just_bc_small),3:persistent_semantic_status(info/ok/warn/err),4:deliberate_high_emphasis,5:busy/media_bg,6:canonical_brand_logo];outlined→filled_never_sole_state_cue;
  composition:bare_Icon_never_clickable(wrap_in_Button/IconButton/Link);informative_icon⇒accessible_name;decorative_icon⇒paired_w/_text+`aria-hidden`;avoid_decorative_icons_in_section_headings/tabs;
}
§BIDIRECTIONALITY{
  principles:preserve_meaning_not_coordinates;content_dir≠layout_dir(URLs/code/dates_keep_own_dir_via_isolation);inline_start/end_for_reading_order/nav/overlays;
  artwork:mirror/swap_directional_cues(prev/next/back/fwd/progression/breadcrumb_`/`)EXACTLY_ONCE(¬double_mirror_Unicode_bidi_glyphs);keep_physical/symmetric/brand/media/chart/clock/vertical_artwork_stable;
  interaction_&_a11y:keyboard_arrows+drag/resize/scroll_follow_rendered_dir_at_interaction_time;semantic_labels(`Previous`/`Next`¬`Left/Right arrow`);hit_target_stays_centered_and_full_size_in_RTL;SSR/first_paint_dir_matches_region(¬JS_flash);
}
§MOTION_AND_REORDER{
  no_per_frame_layout:animate_only_`transform`/`translate`/`scale`/`rotate`/`opacity`/edge_clip;layout_changes_once(¬`height`/`width`/`top`/`margin`/`grid-template-rows`_per_frame);sibling_layout_motion=opt_in_only;
  hover_to_display:entry_delay+exit_guard_ON_by_default(tooltips,hover_cards,hover_menus/flyouts,container_reveals;expose_`delay`/`hideDelay`_ms);keyboard_focus_reveals_immediately;coarse/touch_never_hover_gated;group_handoff_skips_entry_delay_between_open_siblings;
  reduced_motion:opacity_cross_fade_≤200ms_under_EVERY_pointer(no_travel/scale/spring;no_core_opt_out);direct_drag+post_throw_momentum_coast_continues_natively;snaps/dismissals/paging_cross_fade;in_place_values(progress)_&_color_only_changes(hover/select/press_onset)_apply_at_once(touch_press_release_keeps_≤200ms_fade);theme_`reducedMotion:'always'|'system'`;
  ordered_reorder:start_from_explicit_handle(focus_stays_on_handle);default=stationary_dimmed_source+non_elevated_moving_preview+accent_insertion_line,commit_once_on_drop(¬live_slide_aside);opt_in_shift_feedback_requires_midpoint_hysteresis(candidate_changes_only_after_dragged_center_passes_slot_center);keyboard_shares_same_cue;reduced_motion_updates_directly/cross_fades;
}
