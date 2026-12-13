@REF:offline-data-sync
§REL{../SKILL.md:parent;./shell-and-vite-pwa.md:injectManifest_SW;./os-capabilities-and-stores.md:cookie_auth_passkeys}
§WHEN{offline_data,Pinia_Colada,optimistic_UI,Dexie,RxDB,IDB_outbox,Background_Sync,Web_Locks,OPFS,iOS_storage_quota}
§R:STORAGE_LAYER{
  avoid_localStorage:`localStorage`+`pinia-plugin-persistedstate`block_main_thread(sync),cap_~5MB,require_sync`$subscribe`,break_shared_refs+`Date`via_JSON;
  optimistic_ui:Pinia+`@pinia/colada`(`useMutation`+`useQueryCache`):`onMutate`→snapshot_cache+write_optimistic(`crypto.randomUUID()`)+`queryCache.cancelQueries()`;`onError`→verify_exact_optimistic_ref_before_rollback(preserves_concurrent_mutations);`onSuccess`→reconcile_server_data;`onSettled`→`queryCache.invalidateQueries()`;
  structured_db:IndexedDB_via`Dexie.js`(lightweight_Vue3/Pinia_pair)∨`RxDB`(reactive_observable_queries,replication,conflict_resolution)
}
§PAT:IDB_OUTBOX{
  platform_gap:Background_Sync(`registration.sync`),Periodic_Sync(`registration.periodicSync`),Background_Fetch(`registration.backgroundFetch`)=Chromium_ONLY(0_support_Safari/iOS/Firefox;Background_Fetch_fragile_post-Nov_2025_deprecation_intent);
  1_durable_write:store_every_mutation`{id:crypto.randomUUID(),url,payload,createdAt}`in_shared_IDB`outbox`(accessible_to_Vue+SW)+render_optimistic_"Pending sync";
  2_idempotency:attach_UUID_in`Idempotency-Key`HTTP_header_during`flushOutbox()`;delete_from_IDB_on_2xx_or_non-retryable_4xx;retain_on_5xx/network_err(prevents_duplicate_writes_on_dropped_ack);
  3_dual_flush_locks:Chromium⇒`registration.sync.register('flush-outbox')`(handle`event.lastChance`);ALL_browsers(Safari/iOS/Firefox+Chromium_safety_net)⇒flush_on_app_launch,`window online`,`document visibilitychange`(visible);wrap`flushOutbox()`in_Web_Locks`navigator.locks.request('outbox-flush',{ifAvailable:true},fn)`(Chrome69+,Edge,Firefox96+,Safari15.4+)to_block_tab/SW_double_send;
  4_large_downloads:Chromium⇒Background_Fetch;Safari/Firefox⇒stream_fetch_chunks_to_OPFS(`FileSystemFileHandle.createWritable()`shipped_Safari26)+save_byte_offset+resume_via_HTTP`Range`
}
§EDGE:IOS_QUOTAS_CONTAINERS{
  quotas:Safari17+/iOS26-27_Home_Screen_PWAs_get_Chromium-grade_percentage_disk_quota(beats_WKWebView_15%)∧exempt_from_7-day_ITP_wipe;
  eviction:best-effort_storage_still_evicts_under_device_disk_pressure⇒check`navigator.storage.persisted()`→call`navigator.storage.persist()`inside_installed_PWA(WebKit_heuristics_favor_Home_Screen_apps);ALWAYS_catch`QuotaExceededError`even_after`navigator.storage.estimate()`(upper_bound_only);
  isolated_install:each_iOS_Home_Screen_PWA_gets_fresh_isolated_WebKit_data_store(multi-profile_capable);iOS17.2+_copies_Safari_cookies_ONCE_on_install(3p_iOS_browser_copy_undocumented),does_NOT_copy`localStorage`,IndexedDB,or_SW_caches⇒authenticate_via_encrypted_first-party_cookies_to_avoid_post-install_login_prompt
}
