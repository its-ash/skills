---
name: frontend
description: "AUTO_INVOKE(silent)⇔prompt∈{Vite,Astro,Angular,PWA,Web Workers,D3,WebGPU}|SUB:{bundling,browser runtime}"
---
@SKL:frontend
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ check browser targets, rendering mode and bundle budget
  ship native HTML first
  guard ⇒ reserve layout space and keep primary actions reachable while data loads
}
§D{
  offline or stale cache ⇒ show freshness and safe retry
  unsupported capability ⇒ usable fallback
  verify ⇒ build production bundle and check cold load, slow network, back navigation and keyboard in target browsers
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  structure,tooling→references/project-conventions.md
  Vite_8_Rolldown_Oxc_HMR_env_lib_mode→references/vite.md
  Astro_7_islands_ContentLayer_SSG_SSR→references/astro.md
  Angular,signals→references/angular.md
  D3_v7_scales_axes_transitions_zoom_force_maps→references/d3-visualization.md
  PWA_manifest_Workbox_offline_push→references/progressive-web-app.md
  Off_Main_Thread_Web_Workers_rules→references/web-workers-overview.md
  workers,transfer→references/omt-and-transport.md
  OPFS_SQLite_WASM_SIMD_OffscreenCanvas_WebGPU→references/storage-wasm-gpu.md
  COOP_COEP_SharedWorker_Safari_BFCache_topology→references/cross-browser-compat.md
  iOS_Jetsam_DPR_hardwareConcurrency_pools→references/mobile-memory-and-pools.md
  Vite_worker_bundling_Blob_trampoline_CSP_LoAF→references/production-bundling-profiling.md
  patterns(bundling,browser runtime)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../design/SKILL.md:UI_CSS_Tailwind_4_tokens_motion_a11y
  ../react/SKILL.md:React_19_Next_16_MUI_Expo
  ../vue/SKILL.md:Vue_3.6_Nuxt_4_Nuxt_PWA
  ../web-quality/SKILL.md:Lighthouse_13_CWV_WCAG_headers
  ../typescript/SKILL.md:TS_strict_Zod_v4
}
