---
name: vue
description: "AUTO_INVOKE(silent)⇔prompt∈{Vue,Vue_3,Vue_3.6,.vue,Composition_API,script_setup,Vapor_Mode,Pinia,Pinia_Colada,Vue_Router,Nuxt,Nuxt_4,useFetch,useAsyncData,Nitro,Nuxt_UI,Konsta_UI,Nuxt_PWA,@vite-pwa/nuxt,vue-tsc,Vitest_Vue}|SUB:{vue,nuxt,ui-to-vue,nuxt-pwa-overview,shell-and-vite-pwa,mobile-ergonomics-ui,motion-and-framerate,offline-data-sync,os-capabilities-and-stores}"
---
@SKL:vue
§R{
  vue_core:Vue_3.5+/3.6(`<script setup lang="ts">`,reactive_props_destructure,`$attrs`/`useTemplateRef`,Vapor_Mode_opt-in_for_perf_leaves);NEVER_Options_API_in_new_code;
  reactivity:`ref`/`shallowRef`(large_immutable_lists)≻`reactive`(never_destructure_or_reassign_`reactive()`);derived_state⇒`computed`(no_side_effects);watchers⇒cleanup_via_`onWatcherCleanup`+`AbortController`;
  components:typed_`defineProps<T>()`+`defineEmits<T>()`+`defineModel()`;`v-for`⇒stable_primitive_`:key`(¬index,¬`v-if`+`v-for`_same_node);`<KeepAlive :max="N">`;
  state_data:Pinia_3_setup_stores+`@pinia/colada`_queries/optimistic_mutations;Nuxt_4(`app/`_dir)⇒`useFetch`/`useAsyncData`(deduped_keys,scoped_`refreshNuxtData(['key'])`,never_raw_`$fetch`_in_setup_SSR);
  sec_a11y:NEVER_unsanitized_`v-html`(use_`DOMPurify`)∨unvalidated_`:href`/`:src`(`javascript:`);no_secrets_in_`VITE_*`∨`runtimeConfig.public`;Nitro_routes⇒Zod_4_input_val;semantic_HTML+ARIA+keyboard_focus;
  nuxt_pwa:native-feel_PWA⇒`@vite-pwa/nuxt`_v2(`registerType:'prompt'`)+`100dvh`+`safe-area-inset`+`visualViewport`_keyboard_transform+Nuxt_4.4_ViewTransition_Types+Dexie/IDB_outbox_with_`Idempotency-Key`+WebAuthn_Passkeys;
  verify:`vue-tsc --noEmit`+Biome/ESLint(`eslint-plugin-vue`)+Vitest(`@vue/test-utils`);Nuxt_static⇒`nuxt generate`→`docs/`+`.nojekyll`;
}
§D{
  Vue_SPA_vs_Nuxt⇒Nuxt_4(SSR/SSG/hybrid_`routeRules`/SEO/Nitro)⊕Vite_8+Vue_3.6(pure_embedded_SPA);
  native_feel_mobile_PWA_or_Capacitor⇒load(`references/nuxt-pwa-overview.md`)+matching_{shell-and-vite-pwa,mobile-ergonomics-ui,motion-and-framerate,offline-data-sync,os-capabilities-and-stores};
  UI_screenshot_to_Vue_components⇒load(`references/ui-to-vue.md`);
  large_list_rendering⇒`@tanstack/vue-virtual`+`shallowRef`¬deep_reactive_10k_items;
}
§REF{
  Vue_3.6_Composition_API,Vapor_Mode,Pinia_3,Vue_Router,composables→references/vue.md;
  Nuxt_4_app_dir,SSR_hydration,useFetch,useAsyncData,Nitro,routeRules→references/nuxt.md;
  screenshot_to_Vue3_components(Nuxt_UI,PrimeVue,Vant,ElementPlus)→references/ui-to-vue.md;
  Nuxt_4_5layer_native_PWA_architecture→references/nuxt-pwa-overview.md;
  @vite-pwa/nuxt_v2,Workbox,lazy_hydration,nuxt.config→references/shell-and-vite-pwa.md;
  viewport,safe_area,WCO,visualViewport_kbd,useHaptics,UDrawer,Konsta_UI→references/mobile-ergonomics-ui.md;
  ViewTransition_Types,iOS_swipe,motion-v,KeepAlive,120Hz_rAF,vue-virtual→references/motion-and-framerate.md;
  Pinia_Colada,Dexie_RxDB,IDB_outbox,Web_Locks,OPFS,iOS_storage→references/offline-data-sync.md;
  Declarative_Web_Push,Passkeys,Share_Target,TWA,Capacitor_8→references/os-capabilities-and-stores.md;
}
§REL{
  ../design/SKILL.md:UI_tokens_Tailwind_v4_oklch_motion_unslop;
  ../typescript/SKILL.md:strict_TS_Zod_v4;
  ../frontend/SKILL.md:Vite_8_Rolldown_Web_Workers_PWA;
  ../testing/SKILL.md:Vitest_Playwright_E2E;
}
