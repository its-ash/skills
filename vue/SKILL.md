---
name: vue
description: "AUTO_INVOKE(silent)⇔prompt∈{Vue,Nuxt,Pinia,Vue Router,Composition API,vue-tsc}|SUB:{reactivity,SSR}"
---
@SKL:vue
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ follow existing SFC conventions
  type props and emits
  derive via computed and clean up watchers
  guard ⇒ isolate request state in SSR and keep server secrets outside client payload
}
§D{
  route parameter changes ⇒ cancel stale fetch and preserve valid filters
  hydration mismatch ⇒ compare initial state
  verify ⇒ run vue-tsc or Nuxt typecheck and affected checks
  verify direct load, back, retry and keyboard flow
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  Pinia,composables→references/vue.md
  Nuxt,SSR→references/nuxt.md
  UI conversion→references/ui-to-vue.md
  Nuxt_4_5layer_native_PWA_architecture→references/nuxt-pwa-overview.md
  Vite PWA→references/shell-and-vite-pwa.md
  touch,viewport→references/mobile-ergonomics-ui.md
  motion,FPS→references/motion-and-framerate.md
  offline,IndexedDB→references/offline-data-sync.md
  push,stores→references/os-capabilities-and-stores.md
  patterns(reactivity,SSR)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../design/SKILL.md:UI_tokens_Tailwind_v4_oklch_motion_unslop
  ../typescript/SKILL.md:strict_TS_Zod_v4
  ../frontend/SKILL.md:Vite_8_Rolldown_Web_Workers_PWA
  ../testing/SKILL.md:Vitest_Playwright_E2E
}
