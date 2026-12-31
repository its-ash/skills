---
name: react
description: "AUTO_INVOKE(silent)⇔prompt∈{React,JSX,TSX,Next.js,RSC,Expo,React Native,MUI}|SUB:{components,rendering}"
---
@SKL:react
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ keep state near owner
  derive values during render and reserve effects for external synchronization
  guard ⇒ use stable keys and cleanup
  provide pending, empty and recoverable error states
}
§D{
  route or query changes ⇒ cancel or ignore stale results
  server action ⇒ validate and authorize on server
  verify ⇒ run project typecheck and component checks
  verify hydration where applicable, rapid navigation and focus after retry
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  composition,state→references/react-patterns.md
  rerenders,waterfalls→references/react-performance.md
  Next.js,RSC,actions→references/nextjs.md
  MUI_v9_Grid_Stack_sx_slots_BaseUI_theming→references/mui.md
  hooks,forms,a11y→references/hooks-and-ui.md
  Expo,React Native→references/react-native.md
  patterns(components,rendering)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../design/SKILL.md:design_system_Tailwind_4_shadcn_v4_motion_unslop
  ../typescript/SKILL.md:strict_TS_Zod_v4
  ../frontend/SKILL.md:Vite_8_Web_Workers_PWA
  ../testing/references/react-testing.md:RTL_Vitest_Browser_MSW_Playwright
}
