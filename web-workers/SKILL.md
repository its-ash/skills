---
name: web-workers
description: "AUTO_INVOKE(silent)⇔prompt∈{Web_Worker,Off_Main_Thread,OMT,Dedicated_Worker,SharedWorker,OffscreenCanvas,SharedArrayBuffer,Atomics,Transferable,ArrayBuffer,Comlink,scheduler.yield,MessageChannel,OPFS,FileSystemSyncAccessHandle,SQLite_WASM,wasm32_SIMD,WebGPU_fallback,COOP_COEP,crossOriginIsolated,iOS_Jetsam,hardwareConcurrency,worker_pool,Partytown,LoAF,BFCache_worker,Blob_trampoline,worker-src}|SUB:{omt-and-transport,storage-wasm-gpu,cross-browser-compat,mobile-memory-and-pools,production-bundling-profiling}"
---
@SKL:web-workers
§R{
  purpose:Web_Workers_protect_16.67ms_main-thread_frame_budget(¬faster_JS);tasks>50ms=Long_Task⇒degrades_INP;
  omt_split:main_thread=thin_UI_shell(compositor+events);keep_high-freq_data(telemetry,drag,streams)OUT_of_framework_state(typed_arrays/`useRef`/worker_mem+`rAF`);
  break_even:pre-warm_persistent_worker_pool_post-paint(never_spawn_in_event_handler,cold_start=6-70ms);offload_ONLY_sustained_CPU>10-16ms_after_benchmarking_end-to-end_serialization;
  transport:structured_clone≤10KiB_animation-safe;>10KiB_binary⇒Transferable`ArrayBuffer`(`postMessage(msg,[arr.buffer])`,~556x_faster,ping-pong_recycle);keep_canonical_state_in_worker+send_tiny_deltas;
  shared_mem:`SharedArrayBuffer`+`Atomics`Ring_Buffer(O(1),0_GC)ONLY_when`self.crossOriginIsolated&&typeof SharedArrayBuffer!=='undefined'`;`Atomics.wait()`throws_on_main⇒use`Atomics.waitAsync()`;ALWAYS_keep_Transferable_fallback(Android_WebView_unsupported);
  comlink:coarse-grained_batched_RPC_only(¬tight_loops);wrap_large_buffers_in`Comlink.transfer()`;explicitly_call`proxy[Comlink.releaseProxy]()`+`[Comlink.finalizer]`on_teardown;
  yield_main:slice_unavoidable_main-thread_work_into_5-12ms_chunks_via`scheduler.yield()`+`MessageChannel`_macrotask_fallback/paint-valve(every~33ms;Safari_lacks`scheduler.yield()`,tight_yield_loops_starve_paints)+`runId`/`AbortSignal`cancel;
  storage:small_indexed_records⇒worker_IndexedDB;bulk_binary⇒OPFS`FileSystemSyncAccessHandle`;relational/FTS⇒SQLite-WASM+OPFS_Pool_VFS_via_single-active-writer(`SharedWorker`+per-tab_Web_Locks,race_OPFS_vs_network);
  wasm:compile_once(`compileStreaming`)→post`WebAssembly.Module`;enable_128-bit_SIMD_default;AVOID_Memory64_unless>4GiB(no_Safari,10-100%+_slowdown);run_huge_mobile_batches_in_disposable_worker+`worker.terminate()`;
  gpu_canvas:transfer_dense_charts/editors_to_Render_Worker(`OffscreenCanvas`+worker`rAF`);async_feature-detect`navigator.gpu`→cascade_WebGPU→WebGL2→`wasm32`+SIMD_CPU_Worker(~11%_lack_WebGPU);
  coi_tabs:Safari_lacks`COEP:credentialless`⇒use`require-corp`+`CORP`/`CORS`on`/workspace/*`_only(keep_OAuth_unisolated);`SharedWorker`(Baseline_May2026)⇒call`port.start()`with`addEventListener`+fallback_Web_Locks_leader+`BroadcastChannel`(fallback`storage`_event_for_Safari17+_Private);close_handles_on`pagehide`(BFCache);
  flat_topo:spawn_all_Dedicated_Workers_from_main+connect_via`MessageChannel`/`MessagePort`(SharedWorker→Dedicated_fails_in_Safari);use_IIFE_for_SW;never_transfer_Streams_for_Safari<27;
  ios_jetsam:physical_iOS_tab_ceiling~300-450MB_across_main+workers+images+canvas+WASM(65%_Strict_Mode_JIT_purge→100%_silent_kill);keep_WebContent<200-250MB;GIF→MP4/WebM;unmount_hidden_media;cap_DPR≤2;test_on_physical_iPhone(¬Simulator);
  pool_cap:never_trust_raw`hardwareConcurrency`(clamped/farbled)+P/E-core_contention⇒desktop_heavy`min(4,max(1,ceil((hc||4)/2)))`,light`min(6,max(1,(hc||4)-1))`,mobile(`pointer:coarse`|`deviceMemory<=4`)strictly_1-2_workers;
  prod_ship:static`new Worker(new URL('./w.ts',import.meta.url),{type:'module'})`;isolate_worker_imports(no_UI_deps);CDN⇒same-origin_proxy_or_Blob_trampoline+`revokeObjectURL`(¬`data:`URI)+CSP`worker-src 'self' blob:`
}
§D{
  small_RPC_deltas≤10KiB⇒structured_clone¬custom_binary_codec;multi-MB_buffers⇒Transferable`ArrayBuffer`(or_SAB)¬structured_clone;
  live_telemetry_1000Hz_or_audio_DSP⇒SAB_lock-free_Ring_Buffer+`Atomics`¬per-frame`postMessage`;
  unavoidable_main_loop⇒`yieldToMain`(hybrid`scheduler.yield()`+`MessageChannel`)¬`queueMicrotask`(never_yields)∨`setTimeout(0)`(4ms_clamp);
  single-record_updates⇒worker_IndexedDB¬rewriting_OPFS_JSON;bulk_50MB_blobs⇒OPFS`SyncAccessHandle`¬per-record_IDB;multi-tab_SQLite⇒SharedWorker+Web_Locks_single_writer¬per-tab_OPFS_locks;
  3p_analytics_pixels⇒Partytown(Atomics/SAB)¬main_thread;interactive_chat/tight_DOM_scanners⇒keep_off_Partytown;
  CDN_hosted_worker⇒same-origin_proxy_or_Blob_trampoline+`worker-src`¬`data:`URI(30-200%_RAM_bloat);
  mobile_memory_validation⇒physical_iPhone_12-14_30min_session+Console.app_Jetsam_logs¬Xcode_Simulator
}
§REF{
  OMT_architecture,worker_costs,transport_matrix,SAB_Ring_Buffer,Comlink_pitfalls,yieldToMain_helper→references/omt-and-transport.md;
  OPFS_vs_IDB_vs_SQLite,Notion_single-writer_OPFS,WASM_SIMD_Memory64_pthreads,OffscreenCanvas,WebGPU_cascade→references/storage-wasm-gpu.md;
  COOP_COEP_OAuth,SharedWorker_fallback_BFCache,Safari_Private_BroadcastChannel,flat_topology_WKWebView_Streams→references/cross-browser-compat.md;
  iOS_Jetsam_65pct_100pct,GIF_canvas_DPR_traps,hardwareConcurrency_clamping_formulas,bg_throttling_eviction→references/mobile-memory-and-pools.md;
  Vite_bundling,CDN_Blob_trampoline,CSP_worker-src,tri-engine_profiling_LoAF,workload_matrix,4phase_rollout→references/production-bundling-profiling.md
}
§REL{
  ../frontend-development/SKILL.md:React_Vue_virtualization_rendering;
  ../web-quality-audit/SKILL.md:INP_CWV_LoAF_profiling;
  ../nuxt-pwa/SKILL.md:Nuxt4_PWA_OPFS_ServiceWorker;
  ../secure-coding/SKILL.md:COOP_COEP_CSP_TrustedTypes
}
