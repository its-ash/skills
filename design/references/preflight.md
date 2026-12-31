@REF:preflight
§MAP{src:[design](../SKILL.md)(§10,21);dir:[direction.md](direction.md)(§0,3-4,11,14);mot:[motion.md](motion.md)(§5-9,12-19,22);css:[css-implementation.md](css-implementation.md)(§25);core:SKILL.md(§1-2)}

§ANTI{10
  6_abs_bans(match_and_refuse):{
    1_side_stripe:`border-left`/`border-right`>1px_accent_stripe@(card,li,callout,alert)⇒full_hairline|subtle_tint|leading_num/icon|space;
    2_grad_text:`background-clip:text`_gradient⇒solid_hi_ctr_ink+scale/weight;
    3_decor_glass:gratuitous_`backdrop-filter`/frosted_cards(ban_entirely@DEN≥7);
    4_hero_metric_cliche:oversized_stat+tiny_lbl+grad⇒5-part_KPI(val,unit,scope,baseline,freshness);
    5_identical_card_grids:rows_of_same_icon+H+p⇒vary_rhythm,lists,tables,asym_modules;
    6_modal_first_reflex:dialog_for_routine_edit⇒inline_edit|expandable|drawer|prog_disclosure
  };
  2_cliche_checks:{
    1st_order_category_reflex:palette/theme_guessable_from_industry(fin→navy+gold,health→white+teal,obs→dark_blue,crypto→neon_black)⇒FAIL;
    2nd_order_quiet_default:cream+teal+thin_serif+L_txt/R_status_card_split_or_purple_grad⇒FAIL
  };
  words:¬{Elevate,Seamless,Unleash,Next-Gen,Game-changer,Delve,Revolutionize};
  content:¬{John Doe,Acme,Nexus,Lorem Ipsum,egg-avatar,fake-perfect-num};
  visual:¬{neon-glow,grad-txt-hdr,custom-cursor,giant-H1,3-eq-feat-card,unstyled-shadcn,underline-tab,1-side-border(border-[lt]-4,etc)@(card,callout,sel),nested-card,muddy-gray-shadow,loud-solid-badge,float-pill-nav-def,dark:-sprawl_vs_light-dark()};
  tells:¬{em-dash(`—`),double-hyphen(`--`),hero-ver-lbl,01/4,num-eyebrow,date-range,>1-middot/L,pulse/decor-dot,def-<br>-italic-H,1word-italic-accent-H,rot-txt,crosshair-grid,fake-hero-UI,"Quietly trusted by","Field notes",weather/city-strip,micro-meta,"Phase 01",pill-over-img,photo-credit,ver-footer,hero-bot-strip,float-TR-sub,filled-score-bar,scroll-cue,bordered-all-rows,emoji-icons/badges,greeting-headline,exclamation-mark,trailing-period-on-label,bare-delta-no-baseline,sparkline-stat-card,2-equal-charts,fabricated-proof};
  template_check:swap_product_name⇒still_fits?⇒push_copy/visual/signature_harder
}

§SYMPTOM_FIX{
  cluttered/boxy⇒del_unneeded_card_borders+nested_cards,enforce_outer≥2×inner_gap,subtle_tints;
  flat/amateur⇒≤3_ink_tiers+≤2_weights(400/500+600/700),de-emphasize_secondary/sidebar;
  muddy/cheap_colors⇒brand-tinted_OKLCH_neutrals(¬#000/#fff),¬grey/translucent-white_on_color;
  pinched_corners⇒`inner=max(0,outer-pad)`+unify_1_corner_personality;
  jumpy/messy_nums⇒`tabular-nums`,right-align_numeric_cols,uniform_decimals,`-`_empty_cells;
  sluggish/floaty⇒0ms@100+/day,<300ms_ceil,custom_`--ease-out`,GPU_only(`transform`/`opacity`);
  breaks_on_phone⇒4col_collapse(`minmax(0,1fr)`),inputs≥16px,targets≥44px,gate_`:hover`@`(hover:hover)and(pointer:fine)`
}

§CI_STATIC_9(reject_commit_on_hit){
  1:raw_hex(`#[0-9a-fA-F]{3,8}`)|`rgb()`_in_components_outside_`tokens.css`;
  2:`font-size`_in_`em`_units;
  3:`transition:all`|animating_layout(`width,height,padding,margin,top,left`);
  4:`outline:none|0`_without_`:focus-visible`_replacement;
  5:missing_`@media(prefers-reduced-motion:reduce)`_when_motion_exists;
  6:`background-clip:text`_grad|`border-left/right`>1px_accent_stripe_on_card/callout;
  7:missing_`font-variant-numeric:tabular-nums`_on_tables/KPIs;
  8:`user-scalable=no`|`maximum-scale=1`_in_viewport_meta;
  9:em_dash(`—`)|double_hyphen(`--`)_in_user-facing_JSX/HTML_copy
}

§CHK{21_![ ]
  read_design+mem+stack+register+dials(§0-1),sys_honest(§2),redesign_audit(§14);
  3_layer_tokens(0_raw_hex_in_comp),1_theme,1_accent(<80%sat),1_tinted_gray,≤3_ink_tiers,1_r_scale,oklch()+light-dark(),¬#000/#fff,¬em_font-size,≤2_weights(¬<400),0_em-dash/`--`,¬banned_serif/pal,descender_clr(§4);
  tonal_surf(canvas→card→elevated),0_1-side_border(card,callout,alert,sel),¬nested_card,uniform_pad(16/24px),card_gap(8-24px),outer≥2×inner,concentric_r(§4.4,7);
  wireframe_4/8px_ladder(¬arbitrary_px),`minmax(0,1fr)`,shared_start_keylines,inline_input+btn_same_h+top_align+8-16px_gap,field_gap(16-24px),reserved_err_slot(§4.6,4.12);
  full-w_sq_hdr,filled_round_tabs_in_track(¬underline),filled_cb/radio/sw,tonal_badge,tabular-nums+right-align+uniform_dec+`-`_empty+KPI_5parts(§4.6,7);
  dual_gate_contrast(WCAG2.2_AA_no_round+APCA_`|Lc|`)_light+dark,target≥24px(desk≥32-36px_h,touch≥44px,gap≥8px),mob_input≥16px,safe_areas,focus_unobscured,1L_CTA,1_lbl/intent,max_1_primary_CTA/vp,7_states,empty/load/err,red_mot,resp_320/390/1440px+200%_zoom(§4.5,9);
  hero_rules,eyebrow_cap,¬split_hdr,zigzag_cap,≥4_layout_fam,bento_cells,logo_wall<hero(§4.7);
  nav_1L≤80px,mob_collapse,min-h-dvh;
  real_img(AVIF/WebP,inset_outline),¬fake_shot,list>5_reshape,quote≤3L(§4.8-4.10);
  ¬§10_6bans+2cliche_checks+9CI_static_checks;
  anim_why,0ms@100+/d,<300ms_ceil,exit<enter,motion_if_claimed,≤1_marquee,¬scroll_listener(scroll-anim∨IntersectionObserver),<dialog>/[popover],useEffect_cleanup(§5-8,12);
  extreme_data_harden(80char_unbroken_str,empty_list,missing_img,slow_net,200%_zoom);
  allowed_icons(SVG_only,0_emoji,§3),CWV_ok(§8),1_DS;
  raw_CSS⇒§25.E_pass
}
