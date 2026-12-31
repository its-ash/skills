@REF:implementation
@PARENT:[vue](../SKILL.md)
§SCOPE{optional patterns for reactivity and SSR; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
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
  native_feel_mobile_PWA_or_Capacitor⇒load(`nuxt-pwa-overview.md`)+matching_{shell-and-vite-pwa,mobile-ergonomics-ui,motion-and-framerate,offline-data-sync,os-capabilities-and-stores};
  UI_screenshot_to_Vue_components⇒load(`ui-to-vue.md`);
  large_list_rendering⇒`@tanstack/vue-virtual`+`shallowRef`¬deep_reactive_10k_items;
}
