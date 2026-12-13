@REF:motion-and-framerate
§REL{../SKILL.md:parent;./mobile-ergonomics-ui.md:sheets_touch;../../web-quality-audit/references/web-performance.md:CWV}
§WHEN{ViewTransition,Nuxt4.4_toTypes,edge_swipe,motion-v,KeepAlive,120Hz_ProMotion,vue-virtual,content-visibility,WebWorkers}
§PAT:VIEW_TRANSITIONS{
  baseline:single-document_View_Transitions=Baseline_2025(Chrome111+,Edge111+,Safari18.0+,Firefox144+,~93%);cross-doc`@view-transition`in_Chrome/Edge126+,Safari18.2+(Firefox_partial);
  nuxt44_types:enable`experimental:{viewTransition:true}`(respects`prefers-reduced-motion`);in`definePageMeta`attach`types`/`toTypes`/`fromTypes`(static|`(to,from)=>string[]`)→style_with`html:active-view-transition-type(...)`(Chrome125+,Safari18.2+,Firefox147+);runtime_modify_via`page:view-transition:start`hook;
```vue
<script setup lang="ts">
definePageMeta({
  viewTransition: {
    enabled: true,
    toTypes: (to, from) =>
      Number(to.params.id) > Number(from.params.id) ? ['slide-left'] : ['slide-right'],
  },
})
</script>
```
  shared_element:assign_unique`view-transition-name`to_tapped_card+hero(or`view-transition-name:match-element`,Safari18.4+);keep_aspect_ratios_consistent(prevents_bitmap_warp);
  safeguards:{
    1_no_collision:global_route_middleware⇒if`document.startViewTransition`set`to.meta.pageTransition=false;to.meta.layoutTransition=false`(Vue`<Transition>`=fallback_only);
    2_no_network_block:VT_freezes_DOM_paint_until_update_cb_resolves⇒never_await_slow_fetch_in`setup()`;render_cached_Pinia/IDB|skeleton_first,stream_async;
    3_ios_edge_swipe:Safari_plays_unstoppable_OS_back_animation_on_left-edge_swipe⇒detect_edge_swipe/back-restore_and_skip_custom_CSS_slide(prevents_double_animation)
  };
  spring_gestures:use`motion-v`(Motion_for_Vue,JS+WAAPI_hybrid,`AnimatePresence`)for_swipe-to-dismiss,bottom-sheet_inertia,mid-flight_drag
}
§PAT:KEEPALIVE{
  tabs:`<NuxtPage :keepalive="{ include: ['FeedPage', 'SearchPage'] }"/>`∨`definePageMeta({ keepalive: true })`;require_single_root_element;
  gotcha:bare`refreshNuxtData()`refetches`useAsyncData/useFetch`inside_deactivated`<KeepAlive>`pages⇒ALWAYS_scope`refreshNuxtData(['feed'])`
}
§PAT:FRAMERATE_120HZ{
  budget:16.67ms@60Hz,8.33ms@120Hz;
  ios_paradox:ProMotion_native_scroll_ramps_to_120Hz,but_WebKit_caps`requestAnimationFrame`at_60fps(30fps_Low_Power_Mode)across_Safari/PWA/WKWebView;do_NOT_build_apps_around_OffscreenCanvas_scroll_hacks;
  steady_cadence:compute_custom_loops_from_delta_time`(now - lastTime) / 1000`;animate_strictly_GPU`transform`+`opacity`;apply`will-change:transform`only_right_before_motion_then_clear;avoid_stacked`backdrop-filter:blur()`in_scrolling_lists;batch_DOM_reads(`offsetHeight`,`getBoundingClientRect`)separately_from_writes
}
§PAT:LISTS_AND_WORKERS{
  large_lists:`@tanstack/vue-virtual`(v3.13+,18kB)∨Reka_UI_virtualizer→keep_~20-30_DOM_nodes(stable_heights|`measureElement`cache);prevents_iOS_Web_Process_memory_eviction;
  medium_lists(200-5000_uniform):`content-visibility:auto`+`contain-intrinsic-size:auto <median-h>`on_items(NEVER_scroll_container;Chromium+Safari18+,preserves_Ctrl+F+SEO);
  workers:offload_search_index,PDF,image_proc,crypto_via_Vite`?worker`+Comlink|VueUse`useWebWorkerFn`|Partytown(3p_scripts);pass`ArrayBuffer`as_Transferables;keep_worker_imports_lean(Vite_builds_workers_in_separate_Rollup_pass,no_shared_chunks)
}
