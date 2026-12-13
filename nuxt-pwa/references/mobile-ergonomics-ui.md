@REF:mobile-ergonomics-ui
§REL{../SKILL.md:parent;../../design/SKILL.md:CSS_layout_tokens;./motion-and-framerate.md:sheets_motion}
§WHEN{viewport,safe_area,WCO_titlebar,touch_CSS,overscroll,virtual_keyboard,haptics,NuxtUI_Konsta_Ionic}
§CFG:VIEWPORT_META{
```ts
// nuxt.config.ts -> app.head.meta (NEVER set user-scalable=no or maximum-scale=1)
meta: [
  { name: 'viewport', content: 'width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content' },
  { name: 'theme-color', media: '(prefers-color-scheme: light)', content: '#ffffff' },
  { name: 'theme-color', media: '(prefers-color-scheme: dark)', content: '#0f172a' },
  { name: 'apple-mobile-web-app-status-bar-style', content: 'black-translucent' },
]
```
  safe_areas:without`viewport-fit=cover`→`env(safe-area-inset-*)`==`0px`;headers⇒`padding-top:env(safe-area-inset-top)`;bottom_bars/toasts/drawers⇒`padding-bottom:calc(0.75rem + env(safe-area-inset-bottom,0px))`;
  height:shells/drawers⇒`100dvh`(¬`100vh`);static_heroes⇒`100svh`(avoids_scroll_jitter);
  theme_color:Safari26+_tints_installed_Home_Screen_PWAs_only(Chrome_Android_also_tints_tabs,Firefox_ignores)⇒always_pair_media-queried_light/dark`theme-color`
}
§PAT:DESKTOP_WCO{
  manifest:`"display_override":["window-controls-overlay","standalone"]`(ChromeOS126+_also_supports`"tabbed"`+`tab_strip`);
  header_pos:use`env(titlebar-area-x,0)`,`env(titlebar-area-y,0)`,`env(titlebar-area-width,100%)`,`env(titlebar-area-height,40px)`;
  drag:empty_header⇒`-webkit-app-region:drag;app-region:drag;window-drag:move;`(Chrome152_std`window-drag`);interactive_btns/inputs⇒`app-region:no-drag;window-drag:none;`(drag_eats_clicks);
  adapt:listen`navigator.windowControlsOverlay`→`geometrychange`
}
§PAT:TOUCH_CSS{
  tap_box_300ms:`html{-webkit-tap-highlight-color:transparent}`;`button,a,[role="button"],.tappable{touch-action:manipulation}`+explicit`:active`(`transform:scale(0.97)`100-160ms_ease-out);
  sticky_hover_select:gate_hover_in`@media (hover:hover) and (pointer:fine)`;UI_chrome⇒`user-select:none;-webkit-user-select:none;-webkit-touch-callout:none`(NEVER_on`body`);
  overscroll:`html,body{overscroll-behavior:none}`(or`overscroll-behavior-y:contain`);drawers/feeds⇒`overscroll-behavior:contain`;NEVER_hijack_iOS_momentum_with_non-passive`touchmove`+`preventDefault()`;carousels⇒`touch-action:pan-y`,sheet_handles⇒`pan-x`;
  ios_form_zoom:`@media (pointer:coarse){input,textarea,select{font-size:16px}}`+`inputmode`+`enterkeyhint`+`autocapitalize="none" autocorrect="off"`(usernames/codes);NEVER`input.focus()`after`await`(iOS_blocks_keyboard);
  standalone_nav:in-app_back_btn+bottom_tab_bar(`@media (display-mode:standalone)`);iOS_lacks_native_pull-to-refresh⇒explicit_refresh|resume_prompt|guarded_pull(~70px@`scrollTop===0`,off_when_input/modal_open);
  system_dialogs:utility_alerts⇒`-apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,Roboto,sans-serif`
}
§PAT:KEYBOARD{
  Android:viewport`interactive-widget=resizes-content`shrinks_layout_viewport→`100dvh`+bottom_bars_adapt;
  iOS:defaults_to`resizes-visual`∧lacks_VirtualKeyboard_API⇒listen`window.visualViewport`(`resize`+`scroll`)→`kb=Math.max(0,window.innerHeight-vv.height-vv.offsetTop)`→GPU`transform:translateY(-${kb}px)`(¬CSS`bottom`)
}
§PAT:HAPTICS{
  Android:`navigator.vibrate(10)`∨VueUse`useVibrate`;
  iOS:no_Vibration_API⇒`ios-haptics`pattern:hidden`<input type="checkbox" switch/>`(Safari17.4+_Taptic_Engine)+transparent`<label>`over_target_button(forwards_trusted_click,preserves_scroll);
  wrapper:unify_in`useHaptics()`composable_with_silent_degradation
}
§UI_STACKS{
  Nuxt_UI(`<UDrawer>`/Vaul_Vue/Reka_UI)+Tailwind:first-party_Nuxt4+SSR/hybrid;mobile_bottom_sheets(`should-scale-background`,`data-vaul-drawer-wrapper`,inset,keyboard-safe_height);best_for_custom-branded_apps;
  Konsta_UI_v5+Tailwind4:pixel-perfect`k-ios`/`k-material`40+_cmps(ActionSheet,SheetModal,SegmentedControl,Ripple,Hairlines,SafeAreas),0_runtime_deps,keeps_Nuxt_Router+Pinia;
  `@nuxtjs/ionic`:100+_adaptive_cmps+stack_nav+Capacitor_wiring;forces`ssr:false`,bundles_Ionic8/Capacitor7(behind_Cap8),replaces_Vue_Router;
  Framework7_Vue:extensive_iOS/Material_widgets,SPA-focused,replaces_Vue_Router(`f7router`),smaller_Vue_ecosystem
}
