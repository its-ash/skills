---
name: design
description: "AUTO_INVOKE(silent)⇔prompt∈{UI,UX,design system,CSS,Tailwind,shadcn,Figma,motion,usability}|SUB:{interfaces,research}"
---
@SKL:design
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ identify primary user goal
  reuse tokens, typography, components and platform conventions
  guard ⇒ design empty, loading, partial, error, success and disabled states
  give each failure a recovery action
}
§D{
  form failure ⇒ keep input, focus invalid field and announce error
  modal close ⇒ restore focus
  verify ⇒ walk task by keyboard at narrow width and zoom
  check contrast, touch targets, long labels and reduced motion
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  brief,dials,bias_fixes,redesign,site_packs→references/direction.md
  springs,gestures,modern_components,a11y_motion→references/motion.md
  anti_slop_bans,preflight_gate→references/preflight.md
  modern_CSS_architecture(+css/*.md)→references/css-implementation.md
  tokens,components,brand→references/design-system.md,references/component-library.md,references/make-interfaces-feel-better.md,references/visual-design-direction.md,references/brand-theming.md
  mobile,Tailwind,shadcn→references/mobile-design.md,references/tailwind-css.md,references/shadcn-ui.md,references/astryx.md
  UI audit,AG-UI→references/unslop.md,references/ux-ui-optimizer.md,references/ai-generative-ui.md
  Figma,3D,motion,slides→references/figma.md,references/threejs.md,references/gsap.md,references/immersive-web.md,references/motion-react.md,references/motion-canvas.md,references/html-slides.md
  JTBD,SUS,UX metrics,fraud→references/ux-research-overview.md,references/research-workflow.md,references/metrics-and-analysis.md,references/ai-and-fraud-guardrails.md
  contrast_&_lint_gate_scripts→scripts/check_contrast.py,scripts/check_no_lint_bypass.sh
  patterns(interfaces,research)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../react/SKILL.md:React_19_Next_16_MUI
  ../vue/SKILL.md:Vue_3.6_Nuxt_4_PWA
  ../flutter/SKILL.md:Flutter_mobile_desktop_UI
  ../web-quality/SKILL.md:Lighthouse_13_WCAG_2.2_CWV
  ../seo/SKILL.md:CRO_funnels_copywriting_SEO
}
