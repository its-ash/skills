@REF:implementation
@PARENT:[frontend](../SKILL.md)
§SCOPE{optional patterns for bundling and browser runtime; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  architecture:feature_first(`src/features/<name>`),strict_TypeScript,Biome/Oxlint,zero_CLS_skeletons,WCAG_2.2_AA_keyboard+ARIA,CWV_targets(LCP≤2.5s,INP≤200ms,CLS≤0.1);
  vite8_astro_ng:Vite_8(Rolldown+Oxc_bundler,native_ESM,code_splitting);Astro_7(zero-JS_islands_default,Content_Layer_`src/content.config.ts`+`astro/zod`,ClientRouter);Angular_22(zoneless_default,Signals,`linkedSignal`,`httpResource`,SignalForms,OnPush,Vitest);
  pwa_d3:Workbox_7.4/`vite-plugin-pwa`(prompt_update,manifest_maskable_icons,offline_cache);D3_v7(declarative_scales/axes,canvas/WebGL_fallback_for_>5k_points);
  omt_workers:protect_16.67ms_frame_budget⇒pre-warmed_Worker_pool_for_CPU>10-16ms;≤10KiB⇒structured_clone,>10KiB⇒Transferable_`ArrayBuffer`,high_freq⇒`SharedArrayBuffer`+`Atomics`_Ring_Buffer(with_Transferable_fallback);main_slice⇒`scheduler.yield()`+`MessageChannel`;
  wasm_storage_mem:worker_IDB(small) vs OPFS_`SyncAccessHandle`(bulk) vs SQLite-WASM+SharedWorker+Web_Locks(relational);WASM_128bit_SIMD(`compileStreaming`,¬Memory64_on_web);`OffscreenCanvas`+WebGPU→WebGL2→WASM_cascade;iOS_WebContent<200-250MB(Jetsam_guard)+clamped_worker_pool(1-2_mobile,≤4-6_desktop);
}
§D{
  React/Next/Expo⇒load(`../../react/SKILL.md`);Vue/Nuxt/Nuxt_PWA⇒load(`../../vue/SKILL.md`);
  content_first_marketing_docs⇒Astro_7(`astro.md`);enterprise_Angular⇒Angular_22(`angular.md`+`angular/*.md`);
  INP_jank_heavy_compute_WASM_OPFS_canvas⇒load(`web-workers-overview.md`)+matching_{omt-and-transport,storage-wasm-gpu,cross-browser-compat,mobile-memory-and-pools,production-bundling-profiling};
  custom_charts_graphs_maps⇒load(`d3-visualization.md`);
}
