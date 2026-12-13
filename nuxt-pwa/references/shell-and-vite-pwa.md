@REF:shell-and-vite-pwa
§REL{../SKILL.md:parent;./offline-data-sync.md:IDB_outbox_SW;./os-capabilities-and-stores.md:manifest_icons_install}
§WHEN{Nuxt4_PWA_setup,@vite-pwa/nuxt,offline_shell,rendering_mode,Workbox,NuxtLink_prefetch,Lazy_Hydration}
§ARCH:MODES{
  Pure_SPA:`ssr:false`+`nuxt generate`→`.output/public/{index.html,200.html}`+`app/spa-loading-template.html`(splash,prevents_white_flash);highest_offline_resilience,required_for_Capacitor,weak_SEO;fit:internal_tools,SaaS_workspaces,mobile_PWAs;
  Hybrid_RouteRules:`routeRules:{'/':{prerender:true},'/app/**':{ssr:false}}`;high_offline_in_`/app/**`+Workbox_cached_prerendered_public_routes+strong_SEO;fit:e-commerce,bookings,consumer_apps;
  Nuxt_Layers_Split:shared_base_layer→extended_by(SSR_Web_layer+`ssr:false`_Mobile_layer);zero_SSR_compromise+full_Nitro`server/api`_on_web+clean_Capacitor_mobile_target;
  static_rule:static_SPA|mobile_layer¬execute_Nuxt`server/api`⇒point_all_API_calls_to_external_backend_via_absolute_URLs@`runtimeConfig.public`
}
§PAT:VITE_PWA{
  install:`npx nuxt module add @vite-pwa/nuxt`(v2.0.5,Workbox+`@unplugin-pwa/core`;replaces_archived`@nuxtjs/pwa`);exposes_SSR-safe`$pwa`+`usePWA()`(SSR/pre-hydration:`isPWAInstalled===undefined`,flags=`false`);
  generateSW(default):auto_MD5_precache+`navigateFallback`+declarative`runtimeCaching`(NetworkFirst_API,StaleWhileRevalidate_images,CacheFirst+ExpirationPlugin_hashed_assets);
  injectManifest(custom`sw.ts`):switch_when_needed∈{custom_Push_handlers,Web_Share_Target_POST,IDB_outbox_Background_Sync}(Elk_Mastodon_PWA_pattern);
  glob_align:set`workbox.globPatterns`incl`html`(omitting`html`⇒Workbox`non-precached-url`),`cleanupOutdatedCaches:true`,`clientsClaim:true`;when`experimental.payloadExtraction`(default`true`,or`'client'`in_compat_v5)+`experimental.appManifest:true`,module_auto_appends`**/_payload.json`+`_nuxt/builds/**/*.json`∧strips_redundant_revisions_on`<UUID>.json`;
  update_ux:use`registerType:'prompt'`(¬`autoUpdate`mid-form_wipe)→toast("Update ready — Reload")→`$pwa.updateServiceWorker()`,opt`client.periodicSyncForUpdates:3600`(seconds);
  assets:pair`@vite-pwa/assets-generator`(`pwaAssets`inline|external`pwa-assets.config.ts`)+`<NuxtPwaAssets/>`in`app.vue`(replaces`<NuxtPwaManifest/>`);generates_favicons,maskable,Apple_touch,light/dark_iOS/iPadOS_splash+`useAppleSplashScreenPwaIcon`;
  verify:`devOptions:{enabled:true}`=root_SW_reg_debug_ONLY;test_true_offline_routing/precaching_ONLY_on`nuxt build`∨`nuxt generate`_prod_preview
}
§CFG:NUXT_CONFIG{
```ts
export default defineNuxtConfig({
  modules: ['@vite-pwa/nuxt', '@nuxt/image', '@nuxt/fonts'],
  experimental: {
    viewTransition: true,
    payloadExtraction: 'client',
    restoreState: true,
    emitRouteChunkError: 'automatic',
  },
  pwa: {
    registerType: 'prompt',
    registerWebManifestInRouteRules: true,
    client: { installPrompt: true, periodicSyncForUpdates: 3600 },
    pwaAssets: {},
    manifest: {
      id: '/',
      name: 'App Name',
      short_name: 'App',
      start_url: '/?source=pwa',
      scope: '/',
      display: 'standalone',
      display_override: ['window-controls-overlay', 'standalone'],
      theme_color: '#0f172a',
      background_color: '#0f172a',
    },
    workbox: {
      navigateFallback: '/',
      globPatterns: ['**/*.{js,css,html,ico,png,svg,webp,woff2}'],
      cleanupOutdatedCaches: true,
      clientsClaim: true,
    },
  },
})
```
}
§PERF:NUXT4{
  prefetch:`<NuxtLink>`auto_prefetches_on_viewport(backs_off_2G/DataSaver);dense_feeds/auth_dashboards⇒`experimental.defaults.nuxtLink.prefetchOn:{interaction:true,visibility:false}`+strip_auth_route_chunks_on_public_pages_via`build:manifest`hook;
  lazy_hydration:default_on_Nuxt4⇒`<LazyActivityFeed hydrate-on-visible/>`|`hydrate-on-idle`|`hydrate-on-interaction`|`defineLazyHydrationComponent`(reduces_boot_TTI_on_mid-range_mobile);
  fonts_img:`@nuxt/fonts`(self-hosts`/_fonts`+`fontaine`metric-matched_fallbacks)+`@nuxt/image`(`<NuxtImg>`WebP/AVIF,explicit_dims/`aspect-ratio`,eager+high_priority_hero,`decoding="async"`below_fold);
  chunk_recovery:`experimental.emitRouteChunkError:'automatic'`+`experimental.restoreState:true`→recovers_deploy_chunk_mismatch_preserving_state_via`sessionStorage`
}
