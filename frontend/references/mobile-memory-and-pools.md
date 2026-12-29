@REF:mobile-memory-and-pools
§REL{../SKILL.md:parent;./omt-and-transport.md:worker_costs;./production-bundling-profiling.md:iOS_profiling}
§WHEN{iOS_Jetsam,WebKit_memory,Strict_Mode,hardwareConcurrency,deviceMemory,pool_sizing,bg_throttling,storage_eviction}
§EDGE:IOS_JETSAM{
  ceiling:no_disk_swap;WebKit_limit=`min(3GB,min(physical_RAM,jetsam_limit))`(~300-450MB_on_pre-iPhone15);SINGLE_shared_ceiling_covers_main_thread+ALL_workers_FastMalloc+decoded_images+GPU_canvas_backing_stores+WASM_linear_mem;
  escalation:65%⇒Strict_Mode_purges_ALL_JIT_code→immediate_recompilation_CPU/RAM_spike→100%_Kill(~500ms_sync_freeze+silent_tab_reload,0_JS_err);cutting_JS_bundle_20%_can_cut_iOS_crashes_≥50%;
  media_canvas_traps:800×800_60f_GIF≈153MB_GPU_RAM→convert_to_MP4/WebM;`display:none`still_decodes_images→unmount_off-screen_media/canvases;cap_mobile_DPR`Math.min(window.devicePixelRatio,2)`;watch_iOS_WebGL_60fps_compositor_backing-store_growth(kills_in_60-90s_even_with_flat_JS/WASM);multi-MB`localStorage.setItem()`crashes_before`try/catch`;
  testing:NEVER_trust_Xcode_iOS_Simulator(uses_macOS_RAM)⇒run_20-30min_nav_stress_on_physical_iPhone_12-14_with_bg_apps_open;keep_WebContent<200-250MB;check_Console.app/Xcode_for`per-process-limit`|`vm-pageshortage`
}
§PAT:ADAPTIVE_POOLS{
  why_not_raw_hc:big.LITTLE_P/E-cores(2P+8E:2_threads_beat_4_on_CPU_ML)+privacy_clamping(Dec2026_audit):
    Chrome131+:uncapped_hc,`deviceMemory`capped_8GB;
    Safari_macOS:hc_capped_8,`deviceMemory=undefined`;
    Safari_iOS/iPadOS:hc_capped_4(iOS18+,older_2),`deviceMemory=undefined`;
    Firefox_ETP_Strict/RFP:hc_capped_4,`deviceMemory=undefined`;
    Brave_Shields:farbled_hc(8|16)&`deviceMemory`(4|8GB);
    PressureObserver:unsupported_FF/Safari/mobile;
  formulas:{
    desktop_heavy_cpu_wasm_ml:`Math.min(4, Math.max(1, Math.ceil((navigator.hardwareConcurrency || 4) / 2)))`;
    desktop_light_parse_compress:`Math.min(6, Math.max(1, (navigator.hardwareConcurrency || 4) - 1))`;
    mobile_constrained(`matchMedia('(pointer:coarse)')`∨compact_viewport∨`navigator.deviceMemory<=4`):strictly_1-2_persistent_workers(+optional_1_OffscreenCanvas_Render_Worker)
  }
}
§EDGE:BG_SUSPEND_EVICTION{
  timers:desktop_hidden_tabs_clamp_main`setTimeout/setInterval`(1/s@10s→1/min@5min_Chrome88+);workers_bypass_desktop_clamp,BUT_iOS_suspends+purges_background_tabs⇒checkpoint-resumable_workers,flush_dirty_tx_to_IDB/OPFS_promptly,pause_polling/render_on`visibilitychange`,delta-sync_on_foreground;
  quotas:Chrome+Safari17+_PWA≈60%_disk;iOS_WKWebView≈15%;Firefox_best-effort=min(10%,10GiB);Private=heavily_clamped;Safari_evicts_unvisited_origin_storage(~7d_unless_Home_Screen)⇒call`navigator.storage.persist()`,check`estimate()`,treat_local_DB_as_rebuildable_sync_cache
}
