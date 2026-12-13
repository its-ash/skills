@REF:production-bundling-profiling
§REL{../SKILL.md:parent;./cross-browser-compat.md:COOP_COEP_SharedWorker;./mobile-memory-and-pools.md:iOS_Jetsam}
§WHEN{Vite_worker_bundle,CDN_CORS_worker,Blob_trampoline,CSP_worker-src,profiling,LoAF,routing_matrix,rollout_playbook}
§PAT:BUNDLING_CDN_CSP{
  syntax:standardize_on_static`new Worker(new URL('./worker.ts', import.meta.url), { type: 'module' })`(literal_string_req_for_Vite/Webpack5/Angular);
  vite:each_worker_runs_separate_Rollup/Rolldown_pass(duplicates_shared_deps)⇒keep_worker_entries_pure_compute(no_UI_fw/deep_barrels);choose`worker.format:'iife'`(single-file)vs`'es'`(dynamic`import()`inside_worker);
  cdn_cors:`new Worker('https://cdn.../w.js')`throws_same-origin`SecurityError`even_with`ACAO:*`⇒prefer_same-origin_reverse_proxy_for_entry(worker_may`import`/`importScripts`_CORS_CDN_chunks);else_Blob_trampoline+revoke:
```js
export function createCrossOriginWorker(cdnWorkerUrl) {
  const blob = new Blob([`import ${JSON.stringify(cdnWorkerUrl)};`], { type: 'text/javascript' });
  const blobUrl = URL.createObjectURL(blob);
  const worker = new Worker(blobUrl, { type: 'module' });
  worker.addEventListener('message', () => URL.revokeObjectURL(blobUrl), { once: true });
  return worker;
}
```
  avoid_data_uri:NEVER`data:text/javascript,...`(Base64_inflates_V8_string_RAM_30-200%,~2MB_cap,no_HTTP_cache,weak_CSP);
  csp:declare`Content-Security-Policy: worker-src 'self' blob: https://cdn.example.com;`(else_falls_back`child-src→script-src→default-src`blocking`blob:`);`blob:`inherits_parent_CSP;validate_URLs_via`trustedTypes.createPolicy()`when_Trusted_Types_active
}
§PAT:TRI_ENGINE_PROFILING{
  chrome:Incognito+4x-6x_CPU_throttle;Performance→Capture_Settings→enable_Web_Workers(0_Long_Tasks>50ms);`chrome://inspect/#workers`;`chrome://tracing`(`v8.gc`,`v8.runtime_stats`);Heap_Snapshot_Comparison_across_open/close_cycles(0_leaked_Comlink_proxies);prod:`web-vitals`+LoAF_API(Chrome/Edge123+)+sampled`measureUserAgentSpecificMemory()`(Chromium+COI_only);
  safari_ios:USB_physical_iPhone→Safari_Develop→Web_Inspector→Timelines(Inverted_Call_Tree)+Memory_4_buckets(JS,Images,Layers,Page)+Xcode/Console.app_Jetsam_logs(use_Chrome_Heap_Snapshot_as_directional_leak_proxy);
  firefox:`about:debugging#workers`,test_ETP_Strict(hc=4),validate_WebGPU_fallback_Linux/Android;
  msg_telemetry:bracket_heavy`postMessage()`with`performance.now()`(sync_serialization_stall)+include_send_timestamp_in_payload(worker_queue_congestion)
}
§MATRIX:WORKLOAD_ROUTING{
  DOM_chrome_<10ms→Main_UI|direct_mem|fallback:`scheduler.yield()`→`MessageChannel`;
  JSON_CSV_AST_search_crypto→Pre-warmed_Dedicated_Pool(1-2_mob,2-4_desk)|Transferable`ArrayBuffer`(≤10KiB_clone)|universal;
  codecs_physics_CAD_PDF→Dedicated+`wasm32`+128b_SIMD|SAB(if_COI)_or_Transferable_ping-pong|1-thread`wasm32`+SIMD+Transferable;
  charts_2D_3D_video→Render_Worker(`OffscreenCanvas`+`rAF`)|SAB_Ring_Buffer+`Atomics`|Transferable_packets→OffscreenCanvas(or_main`rAF`);
  ML_GPU_compute→Worker+WebGPU(`WorkerNavigator.gpu`)|GPU_Buffers/WGSL|WebGL2→`wasm32`+SIMD_CPU_Worker;
  local_state_offline_writes→Data_Worker+IndexedDB|batched_deltas|universal+`storage.persist()`;
  large_blobs_local_SQL→1_Active_Dedicated+OPFS`SyncAccessHandle`(SQLite_Pool_VFS)|SharedWorker+Web_Locks|Web_Locks_leader+BroadcastChannel+race_OPFS_vs_net;
  shared_WS_auth_sync→`SharedWorker`(Baseline_May2026)|`MessagePort`(`port.start()`)|Web_Locks_leader+BroadcastChannel(`storage`/per-tab_Safari17+_Private);
  static_cache_offline_shell→`ServiceWorker`(Cache_API)|fetch_intercept|HTTP_cache(non-App-Bound_WKWebView)
}
§CHK:ROLLOUT_4_PHASES{
  1_budgets:profile_4x-6x_Chrome+physical_iPhone;virtualize_lists;move_high-freq_state_out_of_UI_fw;kill_GIFs/leaked_observers;slice_main_loops_5-12ms_via`yieldToMain`;
  2_pool:move_CPU>16ms_to_pre-warmed_bounded_pool(1-2_mob,2-4_desk);coarse_RPC+Transferables+Comlink`transfer()`/`releaseProxy()`;same-origin_or_CSP_Blob_trampoline;
  3_data_tabs:IDB_in_worker+optimistic_delta_sync;collapse_WS_to`SharedWorker`(+Web_Locks_fallback);add_OPFS/SQLite_Pool_VFS_single-writer(async_WASM+race_vs_network);
  4_accel_ios:`OffscreenCanvas`+`wasm32`+SIMD+progressive_SAB_Ring_Buffer+tiered_WebGPU;pass_30min_physical_iPhone_12-14_stress(<200-250MB_WebContent,0_Jetsam_kills)
}
