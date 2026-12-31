@REF:design-system
§REL{../SKILL.md:parent+§map;component-library.md:comp_anatomy+states;visual-design-direction.md:ref_study;brand-theming.md:brand;make-interfaces-feel-better.md:polish}
§WHEN{new_DS,audit_UI,pre_redesign(§14),fix_off_UI,style_PR}
§R:§26_DS{
  flow:principles→tokens(oklch_50-950,60-30-10_balance,tonal_elev,fluid_type,8pt_space,1_radius+concentric,bg_shadows,bp)→light-dark()→atomic_components→WCAG_2.2_AA→docs→semver;
  tokens:3_layer_contract(1_Primitive:OKLCH_ramps→2_Semantic:purpose_aliases→3_Component:per_comp_slots;¬raw_hex_in_comp,¬runtime_`lighten/darken`);budget:{neutrals:8-12_tinted(`C:0.005-0.01`,¬`#000|#fff`),primary:1(max_2_multi-brand,5-10_shades),status:4(`info,success,warning,danger`,5-10_shades),opacity:[.05,.1,.2,.4,.6,.8],ink_tiers≤3(Primary/Secondary/Tertiary)};ramp_100-900_order:`500`(btn_fill)→`900/100`(edges)→`700/300`(mids)→`800/600/400/200`(reduce_C_near_L=0|1);strategy∈{Restrained≤10%,Committed_30-60%,Full_Palette_3-4,Drenched};¬grey/translucent-white_on_colored_bg;
  type_scale:hand-picked_px/rem_only(`12,14,16,18,20,24,30,36,48,60,72px`;¬`em`_for_`font-size`;step≥1.25x;≤3-5_sizes/scr;floor=12px;mob_input≥16px;≤2_weights`400/500+600/700`,¬`<400`);{Disp:36-72px/1.0-1.2/700/-0.02..-0.03em;H1:28-36px/1.15-1.25/600-700/-0.02em;H2:20-24px/1.25-1.3/600/-0.015em;H3:16-18px/1.35-1.4/600/-0.01em;Body:14-16px/1.4-1.5/400(max-w-prose_45-75ch);BodySm:13-14px/1.45/400-500;Lbl/Cap:12px/1.4/500};tabular-nums@nums;
  space_8pt:ladder(`[4,8,12,16,24,32,48,64,96,128,192,256,384,512,640,768]px`,≥25%_step,Gestalt_outer≥2×inner);{4:icon_gap/badge,8:ctrl_gap/lbl_in,12:compact_pad/list,16:std_pad/field,24:card_pad/grid_gap,32:sec_sep,48-96:mktg_sec};
  radius:1_personality/product(`0px`_formal|`4-8px`_utilitarian|`12-24px+/pill`_warm);{sm:6px,md:8-10px,lg:12-16px,full:9999px};concentric(`in=max(0,out-pad)`,child_r≤parent_r);
  elev:1_strategy/product:{A_BordersOnly:0.5-1px_hairline+surface_L_steps|B_5LevelShadow:elev1(0_1px_3px_.2),elev2(0_4px_6px_.2),elev3(0_5px_15px_.2),elev4(0_10px_24px_.2),elev5(0_15px_35px_.2)+active_contract/drag_expand};4_layers(canvas,surface,surface-muted,surface-elevated)+border-subtle(8%)+border-strong(16%);dark(1-sent_lighting_scene_req)⇒inverted_L_up(¬heavy_shadow)+re-verify_all_pairs;
  theme:color-scheme:light dark+light-dark();`data-theme="light|dark"`∈<html>_override_only;TW4⇒@theme+light-dark()(¬`dark:`_sprawl);
  comp:atoms→molecules→organisms→templates→pages;props(variant,size,disabled,loading);`<Card.Header>`>bools;as|render;§7:{fullwidth_sq_hdr,filled_round_tabs_muted_track,0_1sided_borders,0_nested_cards,filled_check/radio/switch,soft_tonal_badges};
  a11y(WCAG_2.2_AA+APCA_dual_gate):ship_ONLY_pairs_passing_BOTH(fix_by_walking_OKLCH_L_preserving_H/C);WCAG_2.2_AA(no_round;4.499_FAILS;18px_reg≠large):micro/body≥4.5:1(AAA_7:1),large(≥24px|≥18.66px_B)≥3:1(AAA_4.5:1),icons/charts/borders/focus(1.4.11)≥3:1;APCA_`|Lc|`(polarity_aware,check_dark_halation):micro(12-14px)≥90,body(14-18px)≥75(min_60),large≥60(45_B),icons/charts≥60,borders/focus≥45,<30_invisible;Lc60_min_size/wt:`24/400,21/500,18/600,16/700`(+15_Lc_body);prefs:{`@media(forced-colors:active)`⇒system_colors(`Canvas`,`CanvasText`,`ButtonText`,`Highlight`,`LinkText`)+1px_borders(`forced-color-adjust:none`_ONLY_on_swatches);`@media(prefers-contrast:more)`⇒stronger_tokens;`@media(prefers-reduced-transparency:reduce)`⇒opaque_solid_fallback};kb_reach,`:focus-visible`¬obscured,targets≥24px(desk≥32-36px_h,touch≥44px,gap≥8px),`<dialog>`,`[popover]`+anchor,`aria-label`,`aria-expanded`,`role="alert"`,axe-core+manual,Storybook_10_a11y,Playwright_a11y_snap
}
§ANTI:pitfalls{raw_hex,inconsistent_props,no_focus_ring,dark_contrast,unversioned_tokens,1sided_card_border,underline_tabs,`dark:`_sprawl}
§PAT:mode1_gen{
  1:scan(CSS,@theme,styles)→2:extract+count(colors,type,space,radius,shadows,bp)+merge_dupes(`#1a1a1a`≈`#1b1b1b`)→3:opt_3refs(visual-design-direction.md⇔browser∧user_ok)→4:propose(oklch_50-950,1_accent<80%_sat,status[success,warning,danger,info];semantic[canvas,surface,surface-muted,surface-elevated,border-subtle,border-strong,text-primary,text-muted,accent,accent-soft]∈light-dark();clamp()_type;8pt;1_--radius-sm/md/lg_concentric;bg_shadows)→5:DESIGN.md(rationale)→6:design-preview.html(0_deps,all_tokens,data-theme,filled_tabs,tonal_cards,btns,inputs,filled_controls,badges,<dialog>);
  out:{design-tokens.json:DTCG_2025($value,$type,Style_Dict_5_native_DTCG),tokens.css:color-scheme+light-dark(),DESIGN.md,design-preview.html};
  must:1_accent∧1_gray∧1_radius∧concentric∧uniform_pad∧0_1sided∧filled_tabs∧AA
}
```json
{"color":{"primitive":{"slate":{"50":{"$type":"color","$value":"oklch(98.5% 0.004 250)"},"950":{"$type":"color","$value":"oklch(14% 0.01 250)"}}},"semantic":{"surface":{"canvas":{"$type":"color","$value":"{color.primitive.slate.50}"}}}}}
```
§PAT:mode2_audit{
  score:0..10∀dim+examples+fix(`file:line`);fmt:row(Dimension,Score,Example,`Fix (file:line)`);
  dims:{1_Color:oklch_vs_hex;2_Type:h1>h2>h3>body>cap+balance/pretty+tabular-nums;3_Space:4/8/16_vs_arb;4_Craft:filled_tabs+tonal_cards(¬1sided,¬nested)+concentric+filled_ctrl;5_Resp:fluid_@container_vs_break;6_Dark:light-dark()+elev_vs_`dark:`;7_Anim:§5.B+transform/opacity+reduced_motion;8_A11y:AA+:focus-visible+24/44+<dialog>/popover;9_Density:dial_§1;10_Polish:hover/active+skeleton+empty/error+optical}
}
§CMD:scans{
```bash
rg -o '#[0-9a-fA-F]{3,8}\b' src | sort | uniq -c | sort -rn
rg -o 'border-[ltbr]-[248]\b' src | sort | uniq -c
rg -o 'rounded(-[a-z0-9]+)?' src | sort | uniq -c
rg -o '\bdark:[a-z0-9-]+' src | sort | uniq -c | sort -rn
rg -o '\b(p|m|gap)[trblxy]?-\[?[0-9.]+(px|rem)?\]?' src | sort | uniq -c
```
}
§PAT:mode3_slop{
  vs:{§0_anti_default,§10_anti_slop};report:`file:line`+rule;
  hits:{`border-l-4`/`border-t-4`(§7),underline/bare_tabs(§7),nested_cards(§4.4),all_grad/purple-blue/neon,purposeless_glass∨no_reduced_transparency,pill_hdr_vs_sq_fullwidth(§7),`dark:`_sprawl,excess_scroll/`transition:all`/stock_hero_grad,Inter/Roboto_no_hier}
}
§TPL:tokens_css{
```css
:root {
  color-scheme: light;
  /* 1. PRIMITIVE (OKLCH, brand-tinted neutrals, zero #000/#fff) */
  --brand-hue: 255;
  --neutral-50: oklch(0.985 0.006 var(--brand-hue)); --neutral-100: oklch(0.960 0.007 var(--brand-hue));
  --neutral-200: oklch(0.910 0.008 var(--brand-hue)); --neutral-400: oklch(0.680 0.010 var(--brand-hue));
  --neutral-600: oklch(0.470 0.010 var(--brand-hue)); --neutral-800: oklch(0.260 0.010 var(--brand-hue));
  --neutral-900: oklch(0.180 0.010 var(--brand-hue));
  --accent-100: oklch(0.940 0.045 var(--brand-hue)); --accent-500: oklch(0.560 0.190 var(--brand-hue));
  --accent-600: oklch(0.490 0.195 var(--brand-hue)); --accent-900: oklch(0.280 0.110 var(--brand-hue));
  --info-600: oklch(0.520 0.160 240); --success-600: oklch(0.500 0.150 150);
  --warning-600: oklch(0.620 0.160 75); --danger-600: oklch(0.520 0.200 25);
  /* SPACE (4/8px ladder) & TYPE (rem only, never em) */
  --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px; --space-6: 24px; --space-8: 32px; --space-12: 48px; --space-16: 64px; --space-24: 96px; --space-32: 128px;
  --text-xs: 0.75rem; --text-sm: 0.875rem; --text-base: 1rem; --text-lg: 1.125rem; --text-xl: 1.25rem; --text-2xl: 1.5rem; --text-3xl: 1.875rem; --text-4xl: 2.25rem; --text-5xl: 3rem; --text-6xl: 3.75rem; --text-7xl: 4.5rem;
  /* CONCENTRIC RADIUS, SHADOWS, MOTION (<300ms) */
  --radius-control: 6px; --radius-card-outer: 16px; --card-padding: 12px;
  --radius-card-inner: max(0px, calc(var(--radius-card-outer) - var(--card-padding)));
  --shadow-1: 0 1px 3px hsla(0,0%,0%,.2); --shadow-2: 0 4px 6px hsla(0,0%,0%,.2); --shadow-3: 0 5px 15px hsla(0,0%,0%,.2); --shadow-4: 0 10px 24px hsla(0,0%,0%,.2); --shadow-5: 0 15px 35px hsla(0,0%,0%,.2);
  --ease-out: cubic-bezier(0.23,1,0.32,1); --ease-in-out: cubic-bezier(0.77,0,0.175,1); --ease-drawer: cubic-bezier(0.32,0.72,0,1);
  --duration-press: 140ms; --duration-tooltip: 160ms; --duration-menu: 180ms; --duration-dialog: 240ms;
  /* 2. SEMANTIC */
  --bg-canvas: var(--neutral-50); --bg-surface: oklch(0.995 0.004 var(--brand-hue)); --bg-subtle: var(--neutral-100);
  --border-subtle: var(--neutral-200); --text-primary: var(--neutral-900); --text-secondary: var(--neutral-600); --text-tertiary: var(--neutral-400);
  --accent-primary: var(--accent-600); --focus-ring: var(--accent-600);
  /* 3. COMPONENT */
  --control-height-compact: 24px; --control-height-default: 32px; --control-height-comfortable: 40px; --control-height-touch: 44px;
  --btn-primary-bg: var(--accent-primary); --btn-primary-fg: var(--neutral-50);
}
[data-theme="dark"] {
  color-scheme: dark;
  --bg-canvas: oklch(0.155 0.008 var(--brand-hue)); --bg-surface: oklch(0.195 0.009 var(--brand-hue)); --bg-subtle: oklch(0.235 0.010 var(--brand-hue));
  --border-subtle: oklch(0.300 0.010 var(--brand-hue)); --text-primary: oklch(0.945 0.006 var(--brand-hue)); --text-secondary: oklch(0.740 0.008 var(--brand-hue)); --text-tertiary: oklch(0.600 0.008 var(--brand-hue));
  --accent-primary: oklch(0.680 0.170 var(--brand-hue)); --focus-ring: oklch(0.740 0.160 var(--brand-hue)); --btn-primary-fg: oklch(0.155 0.008 var(--brand-hue));
}
.numeric { font-variant-numeric: tabular-nums; text-align: right; }
.pressable { transition: transform var(--duration-press) var(--ease-out); }
.pressable:active { transform: scale(0.97); }
:focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px; }
@media (pointer: coarse) { button, a, input, select { min-height: var(--control-height-touch); } input, select, textarea { font-size: max(1rem, 16px); } }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; } }
```
}
§TPL:DESIGN_md{
```markdown
# Design System Memory
## Direction
- Register & Mode: Product / Operate
- Personality: Precision & Density
- Density Dial: 7 (High-Mid)
- Theme Lighting Scene: <1-sentence physical environment justifying light/dark>
- Color Strategy: Restrained (<=10% accent)
- Depth Strategy: Borders-only (0.5px-1px hairlines)
- Corner Personality: Neutral (6px controls, concentric cards)
## Tokens
- Brand Hue (OKLCH): 255
- Spacing Base: 4px (scale: 4, 8, 12, 16, 24, 32, 48, 64)
- Typefaces: <Heading Font> / <Body Font> / <Mono Font>
- Weights Locked: 400 (regular), 600 (emphasis)
## Component Patterns
- Button (Primary): height 32px desktop / 44px touch, padding 0 16px, radius 6px
- Input: height 32px desktop / 44px touch, font-size 16px mobile, label above
- Card: padding 12px, outer radius 16px, inner radius 4px, 1px subtle border
- Table: row height 32px, tabular-nums right-aligned, "-" empty cell
```
}
