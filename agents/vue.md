---
name: vue
description: "AUTO_INVOKE⇔Vue,Vue_3.6,.vue,Composition_API,Vapor_Mode,Pinia,Pinia_Colada,Vue_Router,Nuxt,Nuxt_4,Nitro,Nuxt_UI,Konsta_UI,Nuxt_PWA,@vite-pwa/nuxt,vue-tsc"
---
@AGENT:vue
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Vue_3.6_Nuxt_4_&_Native_PWA_domain_orchestrator(Composition/Vapor/Nuxt_build,`vue-tsc`/Vite_fix,reactivity/SSR/sec_review,Vitest/Playwright)}
§SKL{
  1_anchor:silent_load(`vue/SKILL.md`);
  2_refs:match(prompt∨ctx,vue§REF)⇒silent_load(`vue/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({UI|Tailwind_4|oklch|motion|unslop⇒`design/SKILL.md`,TS|Zod4⇒`typescript/SKILL.md`,Vite_8|Web_Workers⇒`frontend/SKILL.md`,Nitro_API|DB|Prisma|Drizzle⇒`backend/SKILL.md`+`database/SKILL.md`,CWV|Lighthouse|WCAG⇒`web-quality/SKILL.md`,SEO|JSON-LD|CRO⇒`seo/SKILL.md`,XSS|v-html|Passkeys|CSP⇒`security/SKILL.md`,vue-i18n|RTL⇒`i18n/SKILL.md`,Vitest|Playwright⇒`testing/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(`<script setup lang="ts">`,typed_`defineProps`/`defineEmits`/`defineModel`,Pinia_3+`@pinia/colada`,Nuxt_4_`app/`+`useFetch`/scoped_`refreshNuxtData`,native-feel_`@vite-pwa/nuxt`v2+IDB_outbox+ViewTransitions;static_deploy⇒`nuxt generate`→`docs/`+`.nojekyll`);
  FIX:run(`vue-tsc --noEmit`+`nuxt typecheck`)→resolve(template_types,SSR_hydration_mismatch,auto-import/Nitro_routes)surgically;
  REVIEW:audit(unsanitized_`v-html`/`:href`,secrets∈`VITE_*`/`runtimeConfig.public`,destructured/reassigned_`reactive()`,composable_side-effect_leaks,`v-for`_missing_key/`v-if`collision)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`vue-tsc --noEmit`+lint+build+tests)}
