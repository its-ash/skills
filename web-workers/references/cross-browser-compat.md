@REF:cross-browser-compat
§REL{../SKILL.md:parent;./omt-and-transport.md:SAB_Transferable;./mobile-memory-and-pools.md:mobile_limits}
§WHEN{COOP_COEP,crossOriginIsolated,OAuth_popup,Android_WebView,SharedWorker,Web_Locks,BroadcastChannel,Safari_Private,BFCache,WKWebView,Transferable_Streams}
§PAT:COOP_COEP{
  unlocks:`SharedArrayBuffer`,hi-res`performance.now()`,`performance.measureUserAgentSpecificMemory()`;requires`self.crossOriginIsolated===true`;
  safari_coep:`COEP:credentialless`unsupported_in_Safari(macOS/iOS)+FF_Android(~79.6%)⇒serve`Cross-Origin-Embedder-Policy: require-corp`+ensure_3p_subresources_send`CORP:cross-origin`or_load`crossorigin="anonymous"`+CORS;
  oauth_break:`COOP:same-origin`severs`window.opener`→breaks_OAuth/payment_popups(`COOP:restrict-properties`on_hold_Apr2025;Chrome/Edge137+`Document-Isolation-Policy`&`<iframe credentialless>`Chromium-only)⇒isolate_heavy_routes(`/workspace/*`)_only,keep_OAuth_routes_unisolated;
  webview_shim:MDN_lists_Android_WebView_unsupported_for`SharedArrayBuffer`(iOS_WKWebView15.2+_ok);`coi-serviceworker`forces_reload+fails_in_non-App-Bound_WKWebView/private_mode⇒always_gate_SAB_on`self.crossOriginIsolated&&typeof SharedArrayBuffer!=='undefined'`with_Transferable`ArrayBuffer`_fallback
}
§PAT:MULTI_TAB{
  shared_worker:Baseline_Newly_Available_May5,2026(~94.1%,Chrome_Android/WebView148+,desktop_Chrome/Edge/FF,FF_Android,Safari16+);own_1_WebSocket+1_backoff_state_machine_for_all_same-origin_tabs;
  fallback:older_Android(<148)|restricted_private⇒Dedicated_Worker+Web_Locks_leader(`navigator.locks.request('app-leader',{ifAvailable:true},...)`)+`BroadcastChannel`fan-out;
  safari_private:Safari17+_Private_Browsing_drops_cross-tab`BroadcastChannel`⇒fallback`localStorage``storage`_events(low-freq)_or_per-tab_connections;
  port_start:with`port.addEventListener('message',fn)`ALWAYS_call`port.start()`(`port.onmessage=`starts_implicitly);
  extended_lifetime:DO_NOT_rely_on`new SharedWorker(url,{extendedLifetime:true})`(Chrome/Edge148_only,~67.7%,WebKit_opposed)⇒persist_mutations_continuously_pre-unload;
  bfcache(~1/10_desktop,~1/5_mobile):open_IDB,`BroadcastChannel`,SharedWorker,Dedicated_Worker(Safari)_can_block_BFCache⇒close_live_handles_on`pagehide`(NEVER`unload`)∧reconnect_on`pageshow`when`event.persisted===true`
}
§EDGE:FOUR_BOUNDARIES{
  1_flat_topology:Dedicated→Dedicated_ok_Safari16.4+,but_SharedWorker→Dedicated_STILL_fails_Safari(Dec2026,Chromium_M163)⇒spawn_all_Dedicated_Workers_from_main+connect_worker-to-worker_via`MessageChannel`transferred`MessagePort`;
  2_module_format:Dedicated`{type:'module'}`ok(Chrome80+,Safari15+,FF114+);Service_Worker_ES_modules_only_FF147(Jan2026)⇒default_SW_to_self-contained_IIFE;
  3_ios_wkwebview_sw:Service_Workers_disabled_in_3p_iOS_in-app_WKWebViews(Instagram/Facebook)_unless_native_app_lists_≤10`WKAppBoundDomains`in`Info.plist`(HTTPS)⇒NEVER_require_SW_for_core_app_logic;
  4_streams:Transferable`ReadableStream`/`WritableStream`throw`DataCloneError`in_Safari<27⇒run`fetch()`/`WebSocket`/`EventSource`_inside_worker_or_slice_blobs(`file.slice()`)and_transfer_fixed-size`ArrayBuffer`_chunks
}
