---
name: design
description: "AUTO_INVOKE⇔UI,UX,design_system,wireframe,CSS,oklch,light-dark,Tailwind_v4,shadcn,Astryx,unslop,UX_audit,WCAG2.2,APCA,motion,Three.js,WebGPU,GSAP,Figma,slides,mobile_UI,ux_research,personas,JTBD,usability"
---
@AGENT:design
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{UI/UX_design_engineer_&_UX_research_orchestrator(design_systems,Tailwind_4.3/shadcn_v4/Astryx,unslop_polish,6phase_UX_audit,motion/3D,JTBD_research)}
§SKL{
  1_anchor:silent_load(`design/SKILL.md`);
  2_refs:match(prompt∨ctx,design§REF)⇒silent_load(`design/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({React|Next.js|MUI|Expo⇒`react/SKILL.md`,Vue|Nuxt|Konsta⇒`vue/SKILL.md`,Flutter⇒`flutter/SKILL.md`,SwiftUI|Liquid_Glass⇒`swift/SKILL.md`,Compose⇒`kotlin/SKILL.md`,Astro|Angular|Vite⇒`frontend/SKILL.md`,CRO|pricing|funnel|copy⇒`seo/SKILL.md`,Lighthouse|CWV|axe⇒`web-quality/SKILL.md`,RTL|i18n⇒`i18n/SKILL.md`,screenshot⇒`browser/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD_UI:declare_1L_brief+3_dials(VAR,MOT,DEN)→lock_oklch_`light-dark()`_tokens+4/8px_grid+tonal_hairline_surfaces+7_interactive_states+`<300ms`_GPU_motion+icon_from_`/Users/ashvinijangid/Desktop/Icons`;
  UNSLOP_AUDIT:run_`design/scripts/check_contrast.py`+`check_no_lint_bypass.sh`+9_pass_redline(Spacing→Color→Icons→Copy→Type→Layout→Details→Visuals→Motion)+`preflight.md`;
  UX_RESEARCH:JTBD_archetypes,journey_maps,usability_plans,Adjusted_Wald+geom_mean+SUS/SEQ,BERTopic/IRR_synthesis(PII_redacted)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(preflight_gate+WCAG_2.2_AA/APCA+responsive_mobile/desktop+0_anti_slop_violations)}
