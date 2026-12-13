@REF:storage-wasm-gpu
§REL{../SKILL.md:parent;./cross-browser-compat.md:SharedWorker_COI;./mobile-memory-and-pools.md:iOS_eviction_Jetsam}
§WHEN{OPFS,FileSystemSyncAccessHandle,IndexedDB,SQLite_WASM,Notion_OPFS,WebAssembly,SIMD,Memory64,pthreads,OffscreenCanvas,WebGPU}
§PAT:LOCAL_STORAGE{
  tradeoff(50MB_10k×5KB_worker_bench):single-record_update⇒IDB_0.3-5ms_vs_OPFS_full_rewrite_134-320ms(B-tree_wins);bulk_50MB_save⇒OPFS_4.6-9.6x_faster(read_3x_Chrome,level_Safari);SQLite-WASM_over_OPFS_vs_Dexie:~29x_1k_unbatched(12ms_vs_350ms),~28x_10k_tx(64ms_vs_1820ms),~15x_50k_filter(8ms_vs_120ms);PGlite_OPFS_VFS_~2.4x_vs_IDB;
  hybrid_rule:small_indexed_records→worker_IndexedDB;multi-MB_blobs/exports→OPFS;relational/FTS_local-first→SQLite-WASM+OPFS;
  notion_multi_tab_opfs(no_COOP_COEP):
    hazard:`FileSystemSyncAccessHandle`exists_ONLY_in_Dedicated_Worker(¬SharedWorker)+exclusive_lock(`readwrite`→`NoModificationAllowedError`on_2nd_tab;`mode`option_Chromium121+_only,¬FF/Safari);
    arch:1:each_tab_holds_infinite_Web_Lock(`navigator.locks.request(...)`)released_instantly_on_close/crash;2:central`SharedWorker`elects_1_active_writer_tab+routes_all_queries_to_its_Dedicated_Worker(`PRAGMA locking_mode=exclusive`,hot_read_cache);3:Dedicated_Worker_writes_OPFS_via_SyncAccessHandle_Pool_VFS(no_SAB/COI);
    safeguards:load_SQLite_WASM_100%_async(protect_initial_load);race_local_OPFS_read_vs_remote_network_API_on_nav(protects_slow_mobile_flash;Notion:+20%_global,+28-33%_AU/CN/IN)
}
§PAT:WASM_WORKERS{
  strength:2.9-4.1x_vs_naive_TS,ties_tuned_TS_median,wins_on_<±1.5%_variance(0_JIT/GC_stalls)+linear-memory_previews(87B_JSON_in→12.3-14ms_flat@4096px);streaming_compile_~0.8ms;
  lifecycle:preload`.wasm`→`WebAssembly.compileStreaming(fetch(url))`once→post`WebAssembly.Module`to_workers→each_worker_runs`WebAssembly.instantiate()`once+caches;
  simd:enable_128-bit_WASM_SIMD_default(Baseline_Mar2023,~96.75%,Safari16.4+,2-4x_speedup,no_headers);
  memory64:AVOID_unless_>4GiB(Chrome/Edge133+,FF134+,~73-76%,NO_Safari_late2026;10-100%+_slowdown_from_software_bounds_checks_without_4GiB_guard);use`wasm32`or_Emscripten`-sMEMORY64=2`;
  pthreads:`Atomics.wait()`throws_on_main→deadlocks/spin-waits_on`pthread_join`/mutex⇒compile_with`-sPROXY_TO_PTHREAD`or_pre-allocate`-sPTHREAD_POOL_SIZE`;
  mobile_grow:WASM_linear_memory_is_grow-only∧`memory.grow()`triggers_mobile_crashes⇒keep_long-lived_heaps_small;run_50MB_exports/transcodes_in_disposable_worker+`worker.terminate()`
}
§PAT:OFFSCREEN_WEBGPU{
  offscreen:`const off=canvas.transferControlToOffscreen()`→transfer_to_Render_Worker→worker`rAF`(Chrome69+,FF105+,Safari16.4+)→<1ms_main_JS;
  offscreen_quirks:1:draw_inside_worker`rAF`(or`transferToImageBitmap()`→main`ImageBitmapRenderingContext`);2:worker_text¬inherit_CSS`@font-face`→load`FontFace`into`self.fonts`;3:feature-check`off.getContext('webgl2')`in_worker(Safari_async_2D_resize_quirks);
  webgpu_gaps(late2026,~88.6-89%_global,~11%_missing):Chrome_Linux_Intel_Gen12+_only(AMD/WinARM64_flagged);FF_Win141+/AppleSilicon_macOS145-147+(NO_Intel_Mac/Linux/FF_Android);Chrome_Android12+_Qualcomm/ARM;Safari_strictly_OS-gated_macOS/iOS/iPadOS/visionOS_26+(Safari26_on_Sequoia_has_no`navigator.gpu`);uneven_worker_OffscreenCanvas_WebGPU_on_FF/Safari;tight_mobile_buffer/texture_limits;
  cascade:never_UA-sniff⇒async`navigator.gpu`→`requestAdapter({featureLevel:'compatibility'})`→`requestDevice()`with_minimal`requiredLimits`→fallback_WebGPU→WebGL2→`wasm32`+SIMD_CPU_Worker(Three.js`WebGPURenderer`_handles_3D_cascade)
}
