@REF:omt-and-transport
§REL{../SKILL.md:parent;./storage-wasm-gpu.md:OPFS_WASM_OffscreenCanvas;./mobile-memory-and-pools.md:pool_caps_Jetsam}
§WHEN{OMT_architecture,worker_cold_start,postMessage_cost,Transferable,FlatBuffers,MessagePack,SharedArrayBuffer,Ring_Buffer,Comlink,scheduler.yield,MessageChannel,Partytown}
§ARCH:OMT{
  principle:main_thread=compositor_coordinator+event_dispatcher(16.67ms_budget,>50ms=Long_Task);OMT_shifts_parse/compile_off_FCP/TTI(PROXX:6s_freeze→instant_UI);
  state_split:framework_state=coarse_layout_shape_only;high-freq_values(1000Hz_telemetry,drag_coords,streams)⇒typed_arrays/`useRef`/worker_mem+selective_badges+`rAF`_redraw;
  dom_bypass:dense_scenes⇒C++/WASM+WebGL(Figma_3x_faster_load,60+fps;Photopea_WebGL_layers);docs/tables/feeds⇒virtualize(`react-window`,TanStack_Virtual)+`content-visibility:auto`;
  local_first_ext:Linear_pattern=IDB→in-mem_pool+local_tx_queue+WS`SyncAction`_deltas+data-level_code_splitting(lazy-hydrate_heavy_tables);VS_Code_Web=Worker_Extension_Host+declarative_Activation_Events;
  partytown:quarantine_3p_analytics/pixels_via_Proxy+Atomics/SAB(10x_faster,5%_smaller_vs_SW_sync_XHR;e-com:-67%_TBT,-75%_FID);AVOID_for_interactive_chat_modals,tight`setInterval`_DOM_scanners,sync`event.preventDefault()`
}
§COSTS:WORKERS{
  cold_start:6-25ms_Chrome,15-70ms_Firefox,~40ms_mobile(>16.67ms)⇒pre-warm_small_persistent_pool_post-paint;NEVER_spawn_in_event_handler;
  ram:~1.5MB/idle_worker_Chrome(V8_shared_RO_heap;+7-8MB_without);active_msg_pool+50MB(SAB+20MB,-60%);>30MB_PDF_peak_184.6MB(`worker.terminate()`reclaims_in_12ms);
  break_even:offload_CPU>10-16ms_sustained(e.g.200KB_JSON=20-30ms_mobile,regex_tokenization,crypto,image_ops);benchmark_end-to-end(pre+serialize+exec+deserialize+post);
  payoff:100MB_binary_parse_4.2s→1.1s_in_pool;1M-pt_chart_needs`OffscreenCanvas`(<1ms_main_JS)+SAB(-60%_RAM);16MB`ArrayBuffer`transfer_66.7ms→0.12ms(~556x)
}
§PAT:TRANSPORT{
  structured_clone:`postMessage(obj)`~0.5ms_base;≤10KiB_animation-safe,≤100KiB_100ms_budget;preserves`Map/Set/Date/RegExp/TypedArray`/cycles;throws`DataCloneError`on_fns/DOM/Events;avoid_multi-MB(doubles_RAM);prefer_keeping_canonical_state_in_worker+sending_tiny_deltas(e.g.87B_transform_JSON);
  transferable:`postMessage(msg,[arr.buffer])`;O(1)_~0.12ms/16MB,0_copy,sender`byteLength===0`;TypedArrays_not_transferable(pass`.buffer`);recycle_via_ping-pong_transfers(avoid_GC_churn);
  binary_codecs:pack_graphs_into_1`ArrayBuffer`→transfer(FlatBuffers=near-0-copy_reads/higher_encode;MessagePack=fast_schema-free;Protobuf=schema);skip_for_<10KiB;
  sab_ring_buffer:require`self.crossOriginIsolated&&typeof SharedArrayBuffer!=='undefined'`(MDN:Android_WebView_unsupported)⇒partition_1_SAB=header`Int32Array`(heads)+data`Float32Array`;writer`Atomics.store(heads,ch,(h+1)%CAP)`,reader`Atomics.load()`;worker_sleep`Atomics.wait()`+`Atomics.pause()`(Baseline_Apr2025);main_wait`Atomics.waitAsync()`(Baseline_Nov2025:Chrome90+,Safari16.4+,FF145+);ALWAYS_keep_Transferable_fallback
}
§PAT:COMLINK{
  pitfalls:1:no_per-iteration/pointermove_RPC→batch_1_array/buffer_per_frame;2:defaults_to_structured_clone→explicit`Comlink.transfer(buf,[buf])`;3:`Comlink.proxy(fn)`/remote_classes_allocate`MessageChannel`→call`proxy[Comlink.releaseProxy]()`+`[Comlink.finalizer]`deterministically(¬rely_on_lazy`WeakRef`)
}
§PAT:YIELD_MAIN{
  why:microtasks(`Promise`/`queueMicrotask`)never_yield_to_paint/input;`setTimeout(0)`4ms_clamp_after_5_nested(+8.8%_overhead,~1s_WebKit_bg_throttle);`scheduler.yield()`(Chrome/Edge129+,FF142+,NO_Safari)starves_timers/paints(~100ms)_in_tight_loops;`MessageChannel`unclamped(~0.2%_overhead,universal);
  cancel:guard_every_yield_slice_with_monotonic`runId`or`AbortSignal`so_fresh_input_aborts_stale_work;
```js
const yieldViaMacrotask = () =>
  new Promise((resolve) => {
    if (typeof MessageChannel !== 'undefined') {
      const ch = new MessageChannel();
      ch.port1.onmessage = () => resolve();
      ch.port2.postMessage(null);
    } else setTimeout(resolve, 0);
  });

export async function yieldToMain(needsPaint = false) {
  if (!needsPaint && globalThis.scheduler?.yield) return globalThis.scheduler.yield();
  return yieldViaMacrotask(); // Safari fallback + periodic (~33ms) paint valve
}
```
}
