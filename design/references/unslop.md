@REF:design/unslop
§CREDIT{Adapted from unslop by Damir Sokolovsky (@heydamir, https://heydamir.design/unslop), CC BY 4.0.}
§THESIS{slop_spreads_color+fx_over_chrome;craft_keeps_chrome_quiet∧puts_richness_into_1-2_Moments(rendered_obj,rich_chart,world_scene)+1_Signature_detail;template_check:swap_product_name⇒still_fits?⇒push_copy/visual/signature_harder}
§TRIAGE{
  heavy_slop:many_signs(color,type,icons,copy)⇒full_9_pass_redline;
  light_slop:mostly_designed+few_signs⇒polish_mode(fix_audit_hits_only;keep_brand/palette/type/layout;big_ideas→report_suggestions);
  no_slop:say_plainly+≤3_exact_refinements_only(never_change_good_UI_just_to_differ);
  gate:audit_first→write_5_line_Direction→wait_for_user_approval_pre_edit(skip_only_if_user_said_just_do_it;always_ask_pre_paid_image_gen);render_check≤3x
}
§DIRECTION{
  1_Product:what_it_does+for_whom(1_plain_sent);
  2_Character:2-3_concrete_words(ban:{clean,modern,sleek,minimal,premium});
  3_World:physical_place/material(sets_neutral_tint,accent,visual);
  4_Moments:1-2_rich_focal_points_from_product_world;
  5_Signature:1_product_specific_detail_used_consistently(not_5);
  brand_rule:keep_real_logo/color/font;purple_grad+sparkles+glow≠brand_unless_user_says
}
§PASSES{
  1_Spacing:4px_grid(2px_micro_nudge_ok);equal_things=equal_size;inner_gap<group_gap<section_gap;aligned_icon/label/num_cols;nav_densest(row_32-36px,gap_2-4px,sec_lbl_24px_above/8px_below);sidebar_240-280px,content_cap_1440-1600px,pad_16(compact)|20-24(card)|24-32(page);
  2_Color:1_tinted_neutral_ramp(apps/dash⇒stay_neutral_graphite;landing⇒tint_toward_world);3_text_roles(primary/secondary/muted≥4.5:1);1_accent(rare,≥4.5:1_w/_text;dark_primary_btn=off_white+dark_txt);hairlines=primary_txt@6-10%;dark_depth=surface_steps+hairlines+`inset 0 1px 0 rgba(255,255,255,0.12)`(¬glow/hue_grad/blobs/neon_border);
  3_Icons:0_emoji_in_UI→1_line_set(lucide,16-18px,stroke_1.5,secondary/muted_txt_color,fixed_box_w+8-10px_gap);drop_decor_icons;color_cat→small_status_dot;
  4_Copy:plain_specific_headlines(¬hype,¬`AI-powered`);0_exclamation_marks;0_greeting_headlines(`Welcome back!`→page/period);short_placeholders(`Search`¬`Search anything...`);deltas_name_baseline(`+12% vs last month`);no_trailing_periods_on_headlines/labels/buttons;drop_`PRO`/`New ✨`/`Beta 🚀`;preview_mock_data=plausible;marketing_proof=NEVER_fabricated(mark_`[count]`_or_remove);
  5_Type:1_interface_family+≤1_partner(mono|hero_display_serif);Latin_weights_400-500(rare_600,¬700-900);size+color_for_hierarchy;sentence_case(¬UPPERCASE_TRACKED);tracking≥0_under_16px(-0.02em_at_≥40px,-0.03em_at_≥56px);`tabular-nums`+1_number_format;no_italic_emphasis;
  6_Layout:preserve_sections/order;apps_fill_viewport(never_shrink_to_narrow_center_col);landing_hero=scene_w/_calm_space+product_rising_from_bottom(or_asymmetric_split≥50%_visual);1_primary+≤1_secondary_CTA;quiet_nav(Log_in=text_link);no_dead_empty_band_above_fold;mobile_stacks+simplifies_preview(≥11px);
  7_Details:nested_radius(inner=outer-pad,min_4;ctrl_8-10,card_12-16,panel_14-20;¬all_pills);counts/meta=quiet_mono_txt;shortcuts=keycaps;1_main_chart(≥2/3_w,280-360px_h)+narrower_list/table(¬2_equal_charts);1_accent/chart(rest_neutral,muted_grid,¬rainbow/glow_bars);stat_cards=label+big_num+delta_only(¬sparklines/mini_bars/decor_icons);vary_grid_widths;flat_wordmark/mark;
  8_Visuals:0_filler(blobs/orbs/nebulas/robots/brains/circuits);apps_use_product_moments(code_rendered_objects/charts);landing_scene=1_concrete_physical_sentence;styles:{painted_bg,cinematic_1_obj,soft_matte_3D,studio_product_obj,light_optics,monochrome_engraving,code_effects};avoid_prompted_grain/busy_collage;prompt_order:[Subject,Setting,Light+exact_bg_hex,Style,Composition(calm_text_zone+lower_fifth),Exclusions(no_text/UI/logo),2x_aspect];blend_edges(radial_mask/bg_overlay);WebP/AVIF_2x+high_prio;
  9_Motion:0_looping_decor(`animate-pulse`/`ping`_non_live,shimmer,floating,parallax);0_`transition-all`/`hover:scale`/bouncy_springs;1_curve(`cubic-bezier(0.22,1,0.36,1)`):120-180ms_fb|160-220ms_overlays|300-500ms_enter(rise_6-12px,press_scale_0.97-0.98,stagger_40-60ms_≤6_items);named_props_only(color/bg/border/opacity/transform)
}
§RAMPS{
  dark_graphite:deep=#0f0f10,bg=#141415,card=#19191b,raised=#232325,t1=#ededed,t2=#a1a1a6,t3=#85858b;
  dark_warm:deep=#12110f,bg=#161513,card=#1c1a18,raised=#262421,t1=#efe9de,t2=#aaa398,t3=#8a847a;
  dark_ink:deep=#07080d,bg=#0b0d14,card=#11141c,raised=#1a1e28,t1=#eef0f5,t2=#a3a9b8,t3=#7a8296;
  light_graphite:bg=#fafafa,card=#ffffff,raised=#f4f4f5,t1=#171717,t2=#525252,t3=#737373;
  light_warm:bg=#f7f4ee,card=#fdfbf7,raised=#efe9df,t1=#1f1b16,t2=#5e554a,t3=#7b7266;
  light_ink:bg=#f5f7fa,card=#ffffff,raised=#eceff4,t1=#111827,t2=#4b5565,t3=#6b7487;
  semantic:ok=(dark:#4cc38a,light:#16a34a),err=(dark:#e5484d,light:#dc2626)
}
§CODE_EFFECTS{
  scope:optional,main_visual_only,matches_character;
  types:{glyphs(6-10px_mono_cells_from_product_material_e.g.finance`.:17408$%`,code`.:/{}<>=#`),halftone_dots(arc_r=light*cell/2),dithering(ordered/error_diff_once_on_load),duotone(grayscale+`mix-blend-mode:color`|SVG_feColorMatrix)};
  perf:read_`getImageData`_ONCE_on_load(never_in_rAF);prebake_glyph_atlas;8-12fps(¬60fps);pause_via_IntersectionObserver;cap_DPR≤2
}
§RTL_CJK{
  RTL(ar/fa/ur/he):`<html lang dir="rtl">`+logical_CSS(`ms-`/`me-`/`start-`/`text-start`,¬`scaleX(-1)`_on_containers);mirror_directional_icons_only(¬play/clock/check/search/logo);mixed_text→`<bdi>`/`unicode-bidi:isolate`;signed_nums→`<bdi dir="ltr">`;email/URL/code_inputs=`dir="ltr"`+`text-align:end`;1_digit_system(`Intl.NumberFormat`);
  Arabic:script_font(IBM_Plex_Sans_Arabic|Noto_Sans_Arabic|Readex_Pro|Vazirmatn,¬default_Cairo/Tajawal);letter-spacing=0_ALWAYS(tracking_breaks_joined_letters);no_italic/tatweel;body_15-17px_lh_1.6-1.8,heading_lh_1.3-1.4;punct_`،؛؟`;scripture=verified_exact+reading_face+0_glow/grad+`۝`;
  Hebrew:script_font(Noto_Sans_Hebrew|Rubik|Frank_Ruhl_Libre,¬default_Heebo);lh_1.15-1.25_heading/1.5-1.6_body(1.7-1.9_nikud);geresh_`׳`/gershayim_`״`;1_letter_prefix_hyphen(`ב-2026`);gender_neutral_noun/infinitive_CTAs(`הרשמה`,`שמירה`,¬`הירשם/י`);
  CJK(ko/ja/zh):`<html lang="ko|ja|zh-Hans|zh-Hant">`+script_font(Pretendard/Noto_Sans_KR|Noto_Sans_JP|Noto_Sans_SC/TC,¬Latin_only);headings_600-700_normal(dense_strokes);no_italic;body_lh_1.5-1.7;ko:`word-break:keep-all;overflow-wrap:anywhere`;ja/zh:`line-break:strict`+fullwidth_punct(`、。「」`|`，。“”‘’`);short_headings:`text-wrap:balance`
}
