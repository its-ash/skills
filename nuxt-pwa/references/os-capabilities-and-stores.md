@REF:os-capabilities-and-stores
§REL{../SKILL.md:parent;./shell-and-vite-pwa.md:vite_pwa_config;./offline-data-sync.md:cookie_auth_OPFS}
§WHEN{Declarative_Web_Push,Badging,Passkeys,nuxt-auth-utils,Web_Share,share_target,WakeLock,WebGPU,Richer_Install_UI,Web_Install_API,TWA,PWABuilder,Capacitor_8}
§R:CAPABILITY_GUARD{
  detect_depth:check(interface+option_validity+Permissions_Policy+platform_effect;e.g.`setAppBadge()`resolves_inert_on_Android_Chrome)¬UA_sniffing;
  activation:request_perms_strictly_inside_transient_user_activation(5s_window_post-tap)
}
§PAT:PUSH_BADGE{
  declarative_push:Safari18.4(iOS/iPadOS_Home_Screen,macOS15.5)⇒backend_sends`{"web_push":8030,"notification":{title,body,navigate,app_badge}}`+`window.pushManager`(no_SW_required);OS_auto_displays_if_SW_fails/times_out/ITP_purged(eliminates_silent-push_revocation);backwards-compatible_with_imperative_SW`push`listener;
  ios_push_limits:requires_Home_Screen_install_before`Notification`/`PushManager`exist;every_push_MUST_show_visible_notification(no_silent_bg_push);no_Apple_Dev_Program_needed;
  badging:combine_declarative`app_badge`+`navigator.setAppBadge(n)`/`clearAppBadge()`;renders_on_iOS16.4+_Home_Screen(needs_notif_perm),macOS_Safari17+_Dock,Chromium_desktop(macOS_Chrome152+_needs_notif_perm)
}
§PAT:PASSKEYS_SHARE_OS{
  passkeys:Nuxt4.6++`nuxt-auth-utils`+`@simplewebauthn/server`(v13.3.2+|v14.0.2+)→`defineWebAuthnRegisterEventHandler`+`defineWebAuthnAuthenticateEventHandler`+`runtimeConfig.webauthn.rpID`→finalize_with`setUserSession(event,...)`(cookie_survives_iOS_install_copy,avoids_OAuth_in-app_Safari_bounce);Safari18.4+`PublicKeyCredential.parseCreationOptionsFromJSON`/`parseRequestOptionsFromJSON`/`toJSON`;
  outgoing_share:`navigator.share()`(VueUse`useShare`,iOS14+/files15+,Android75+/files76+);guard_with`navigator.canShare()`;fallback_Async_Clipboard(`ClipboardItem.supports()`,Safari18.4+);
  incoming_share_target:Android/ChromeOS_installed_PWA⇒manifest`share_target`+`@vite-pwa/nuxt``strategies:'injectManifest'`→Workbox`registerRoute('/share',handler,'POST')`→`formData()`→`postMessage`/IDB→`Response.redirect('/share',303)`(works_offline);
  shell_hooks:3-4`shortcuts`(Android,Chromium_desktop,macOS_Safari17.4+_Dock);`"launch_handler":{"client_mode":["focus-existing","auto"]}`+`window.launchQueue`;desktop_Chromium`file_handlers`+`protocol_handlers`(`web+`)
}
§PAT:HARDWARE_FALLBACKS{
  cross_engine:Screen_Wake_Lock(`navigator.wakeLock`/VueUse`useWakeLock`,iOS18.4+_Home_Screen);Media_Session(`navigator.mediaSession`lock-screen/BT);`getUserMedia()`(Safari26+`ImageCapture.grabFrame()`+Speaker_Selection);WebGPU(Safari26+all_engines);`BarcodeDetector`+WASM/Worker_fallback;
  chromium_only:Web_Bluetooth,WebUSB,WebHID,Web_Serial(desktop89+,Android138+_BT/148+_wired,Firefox151+_addon),Web_NFC(Android89+_NDEF),Contact_Picker(Android80+),`showOpenFilePicker`(desktop_only)⇒fallbacks(QR_scan,autofill,`<input type="file">`+OPFS)
}
§PAT:MANIFEST_INSTALL{
  manifest:permanent`id:"/"`(existing_app_migration⇒copy_Computed_App_Id_verbatim_from_Chrome_DevTools);separate`purpose:"any"`vs`"maskable"`(¬`"any maskable"`);retain_PNG`<link rel="apple-touch-icon">`(iOS_ignores_SVG);
  richer_install_ui:`description`(≤324c/7_lines)+JPEG/PNG`screenshots`(320-3840px,ratio≤2.3:1,identical_ratio_per`form_factor`,list`narrow`_FIRST∵Android_evaluates_first_8_entries_only);
  tier1_web_install:`navigator.install()`/`<install>`(Chromium_2026,experimental_Dec_2026;HTTPS+user_activation+explicit`id`+top-level);
  tier2_bip:`beforeinstallprompt`via`@vite-pwa/nuxt`(`$pwa.showInstallPrompt`/`$pwa.install()`),hide_on`appinstalled`,check`navigator.getInstalledRelatedApps()`;
  tier3_ios_sheet:detect`!matchMedia('(display-mode:standalone)').matches && !navigator.standalone && navigator.maxTouchPoints>0`(excludes_macOS_Dock);show_at_high-intent_moment→Share→Add_to_Home_Screen→leave_Open_as_Web_App_on(default_iOS26+)→Add
}
§STORES_CAPACITOR{
  google_play:TWA_via_Bubblewrap(v1.25+/1.27+)|PWABuilder+`/.well-known/assetlinks.json`;API_36(Android16)_req(Aug31,2026);digital_goods⇒Play_Billing(Digital_Goods_API+Payment_Request_API);no_<13;12_testers/14d_new_personal;404/5xx/offline/AssetLinks_fail=crash;instant_web_updates;
  ms_store:PWABuilder(`.msixbundle`+`.classic.appxbundle`);Policy_10.1_domain_ownership(Oct22,2026);free_dev_accounts;instant_web_updates;
  apple_app_store:no_direct_PWA⇒Capacitor_8_via_Nuxt_Layers(`ssr:false`,Node22+,Xcode26/iOS26_SDK_req_Apr28,2026,$99/yr,Guideline_4.2_native_value);WKWebView=15%_quota+`WKAppBoundDomains`+native-bridge_XSS_surface;gate_plugins_via`Capacitor.isNativePlatform()`;
  decision_gate:bridge_to_Capacitor_8_ONLY_for_non-negotiable_iOS_needs(App_Store_search,BLE/NFC,continuous_bg_location/upload,Home_Screen_Widgets/Live_Activities/Siri,HealthKit,push_opt-in_without_A2HS)
}
§CHK:ROLLOUT_5_PHASES{
  1_shell:`@vite-pwa/nuxt`v2+`assets-generator`+permanent`id`+separate_any/maskable+light/dark_splash+`registerType:'prompt'`→verify_offline@prod_build;
  2_ergonomics:`viewport-fit=cover`+safe_areas+`100dvh`+`overscroll-behavior`+no_tap_highlight+`touch-action:manipulation`+16px_inputs+`visualViewport`keyboard+`<UDrawer>`/Konsta+`useHaptics()`;
  3_motion:Nuxt4.4_VT_Types(+iOS_edge-swipe_guard)+`<NuxtPage :keepalive>`+`@tanstack/vue-virtual`+`content-visibility:auto`+Lazy_Hydration+`@nuxt/image`/`@nuxt/fonts`;
  4_offline_data:Pinia_Colada_optimistic+Dexie/RxDB+idempotent_IDB_Outbox(BG_Sync+online/visibilitychange+Web_Locks)+`navigator.storage.persist()`;
  5_os_stores:Passkeys(`nuxt-auth-utils`)+Declarative_Web_Push/Badging+Web_Share/Target+Wake_Lock+Richer_Install_UI/iOS_sheet+Google_Play_TWA(API36)/MS_Store
}
