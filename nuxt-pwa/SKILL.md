---
name: nuxt-pwa
description: "AUTO_INVOKE(silent)⇔prompt∈{Nuxt_PWA,@vite-pwa/nuxt,native_PWA,Nuxt4_PWA,mobile_PWA,offline_first_Nuxt,Workbox_Nuxt,iOS_PWA,Home_Screen_web_app,viewport-fit=cover,safe-area-inset,window-controls-overlay,visualViewport,ios-haptics,UDrawer,Konsta_UI,ViewTransition_Types,NuxtPage_keepalive,Pinia_Colada,Dexie_outbox,Declarative_Web_Push,Web_Install_API,share_target,TWA_Bubblewrap,PWABuilder,Capacitor_8_Nuxt}|SUB:{shell-and-vite-pwa,mobile-ergonomics-ui,motion-and-framerate,offline-data-sync,os-capabilities-and-stores}"
---
@SKL:nuxt-pwa
§R{
  layers:5_integrated(offline_shell→tactile_ergonomics→directional_motion_60-120fps→IDB_offline_sync→OS_hardware_APIs);
  arch_mode:choose(Pure_SPA`ssr:false` | Hybrid`routeRules:{'/':{prerender:true},'/app/**':{ssr:false}}` | Nuxt_Layers_Split)≺code;static_bundle¬run(`server/api`)⇒external_API@`runtimeConfig.public`;
  pwa_mod:`@vite-pwa/nuxt`v2.0.5+`@vite-pwa/assets-generator`(`<NuxtPwaAssets/>`)¬archived`@nuxtjs/pwa`;use`registerType:'prompt'`+`periodicSyncForUpdates`¬silent_mid_form_reload;
  sw_strat:`generateSW`(precache+`runtimeCaching`)default;`injectManifest`(custom`sw.ts`)⇔{Push_handlers,Web_Share_Target_POST,IDB_outbox_Background_Sync};verify_offline@prod_build_only(`nuxt build|generate`);
  ergonomics:`viewport-fit=cover,interactive-widget=resizes-content`(¬`user-scalable=no`);`100dvh`(¬`100vh`);`env(safe-area-inset-*)`;`touch-action:manipulation`;`-webkit-tap-highlight-color:transparent`;16px_inputs@`pointer:coarse`;
  keyboard:Android⇒`interactive-widget=resizes-content`;iOS⇒`visualViewport`(`resize`+`scroll`)→GPU`transform:translateY(-${kb}px)`¬CSS`bottom`;
  motion:Nuxt4.4`experimental.viewTransition:true`+`toTypes/fromTypes`;disable_Vue`pageTransition/layoutTransition`when`startViewTransition`exists;never_block`setup()`on_network;skip_slide_on_iOS_edge_swipe;
  tab_state:`<NuxtPage :keepalive="{include:[...]}"/>`(single_root)∧ALWAYS_scope`refreshNuxtData(['key'])`(bare_call_refetches_deactivated_pages);
  framerate:iOS_rAF_capped_60fps(30fps_LowPower)⇒delta_time_rAF+GPU`transform/opacity`only;large_lists⇒`@tanstack/vue-virtual`(~20-30_nodes);medium(200-5k)⇒`content-visibility:auto`on_items;heavy_CPU⇒Vite`?worker`+Transferables;
  offline_data:Pinia+`@pinia/colada`optimistic_mutations+IndexedDB(Dexie.js|RxDB)¬`localStorage`/`pinia-plugin-persistedstate`(sync_block,5MB_cap);
  sync_outbox:IDB_outbox+`Idempotency-Key`+dual_flush(Chromium`registration.sync`+universal`launch/online/visibilitychange`)+Web_Locks(`navigator.locks.request(...,{ifAvailable:true})`);
  storage_ios:call`navigator.storage.persist()`inside_installed_PWA+handle`QuotaExceededError`;iOS17.2+_copies_cookies_once_on_install(¬localStorage/IDB)⇒auth_via_encrypted_first_party_cookies;
  os_caps:feature_detect_at_depth(iface+option+PermissionsPolicy+effect)∧request_perms_inside_transient_user_activation(5s);standardize_push_on_Declarative_Web_Push(`"web_push":8030`);
  install_ux:permanent_manifest`id:"/"`,separate`purpose:"any"`vs`"maskable"`,PNG`apple-touch-icon`,`narrow`_screenshots_first(Android_8_cap);3-tier(Web_Install_API→`beforeinstallprompt`→iOS_guided_sheet);
  capacitor_gate:stay_pure_PWA+Google_Play_TWA(API_36)+MS_Store;add_Capacitor_8(Nuxt_Layers`ssr:false`)ONLY_for_iOS_blockers(App_Store_search,BLE/NFC,bg_location/sync,Widgets/LiveActivities,HealthKit)
}
§D{
  public_SEO+native_app_workspace⇒Hybrid`routeRules`¬pure_SSR_offline_hacks;
  custom_brand_UI⇒Nuxt_UI(`<UDrawer>`/Vaul_Vue)¬hand_rolled_sheets;strict_iOS_Material_mimic⇒Konsta_UI_v5+TW4¬replacing_Nuxt_Router;
  spring_drag_gestures⇒`motion-v`¬static_ViewTransition_snapshots;
  iOS_haptics⇒`useHaptics()`(Android`useVibrate`+Safari17.4+`<input type="checkbox" switch/>`via_transparent`<label>`)¬Vibration_API_only;
  biometric_auth⇒WebAuthn_Passkeys(`nuxt-auth-utils`+cookie_session)¬third_party_OAuth_redirect_exiting_scope;
  large_offline_media⇒Background_Fetch(Chromium)+OPFS`createWritable()`+HTTP`Range`(Safari26+/Firefox)¬SW_cache_only;
  Chromium_only_hardware(NFC/Contacts/FS_picker)⇒progressive_fallback(QR/autofill/`<input type="file">`+OPFS)¬gating_iOS_flows
}
§REF{
  arch_modes,@vite-pwa/nuxt_v2,generateSW_vs_injectManifest,nuxt.config_tpl,Lazy_Hydration,NuxtLink_prefetch,NuxtImg,NuxtFonts→references/shell-and-vite-pwa.md;
  viewport,safe_areas,WCO_titlebar,touch_CSS,visualViewport_keyboard,useHaptics,NuxtUI_Konsta_Ionic_Framework7→references/mobile-ergonomics-ui.md;
  Nuxt4.4_ViewTransition_Types,iOS_edge_swipe,motion-v,KeepAlive_refreshNuxtData,120Hz_ProMotion_rAF,vue-virtual,content-visibility,WebWorkers→references/motion-and-framerate.md;
  Pinia_Colada_optimistic,Dexie_RxDB,IDB_Outbox,Idempotency-Key,Web_Locks,OPFS_Range,iOS_storage_quotas_cookie_copy→references/offline-data-sync.md;
  Declarative_Web_Push,Badging,Passkeys_nuxt-auth-utils,Web_Share_Target,WakeLock,MediaSession,WebGPU,Richer_Install_UI,TWA_MSStore_Capacitor8,5phase_rollout→references/os-capabilities-and-stores.md
}
§REL{
  ../frontend-development/SKILL.md:Nuxt4_Vue3_Pinia_core;
  ../design/SKILL.md:CSS_tokens_layout_motion;
  ../web-quality-audit/SKILL.md:Lighthouse_CWV_a11y_headers;
  ../secure-coding/SKILL.md:WebAuthn_cookies_CSP_XSS
}
