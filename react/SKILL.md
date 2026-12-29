---
name: react
description: "AUTO_INVOKE(silent)⇔prompt∈{React,React_19,React_19.3,JSX,TSX,.tsx,.jsx,ReactCompiler,ViewTransition,useEffectEvent,useActionState,Next.js,Next_16,App_Router,Server_Components,RSC,Server_Actions,CacheComponents,Turbopack,TanStack_Query,TanStack_Router,TanStack_Start,useSuspenseQuery,MUI,MUI_v9,SxProps,shadcn,React_Native,Expo,Expo_58,FlashList,NativeWind}|SUB:{react-patterns,react-performance,nextjs,mui,hooks-and-ui,react-native}"
---
@SKL:react
§R{
  arch:feature_first(`src/features/<name>/{api,components,hooks,types}+index.ts`);path_aliases(`@/*`);`interface`_for_props;
  react19:React_19.3+React_Compiler_1.0(`eslint-plugin-react-hooks`_v7⇒omit_manual_`useMemo`/`useCallback`/`memo`_unless_measured);`useEffectEvent`_for_non-reactive_callbacks;`<ViewTransition>`+`<Activity>`;immutable_`toSorted()`(¬mutating_`sort()`);
  data_suspense:server_state⇒TanStack_Query_v5(`useSuspenseQuery`+`<Suspense>`+`<ErrorBoundary>`,¬`useEffect`+`useState`_fetch,¬CLS_spinner_early_return);long_lists⇒`@tanstack/react-virtual`;
  nextjs16:Next.js_16.4_App_Router⇒RSC_by_default(`'use client'`_only_at_interactive_leaves);`use cache`+CacheComponents+`revalidateTag`/`updateTag`;`proxy.ts`for_edge_rewrites;Server_Actions_validated_with_Zod_4+authz_inside_action;eliminate_async_waterfalls(`Promise.all`/preload);
  ui_forms:MUI_v9(`Grid size={{xs:12,md:6}}`,`Stack`,`sx`/`SxProps<Theme>`)⊕shadcn/ui_v4+Tailwind_4.3(`../design/SKILL.md`);forms⇒`useActionState`∨TanStack_Form/RHF+Zod_4;keyboard+ARIA_focus;
  mobile_rn:React_Native_0.88+Expo_SDK_58(New_Architecture_default,Expo_Router_typed,FlashList_v2,NativeWind_v4,`expo-secure-store`);
}
§D{
  SSR_SEO_fullstack_React⇒Next.js_16.4(`references/nextjs.md`)⊕TanStack_Start_v1(`references/react-patterns.md`);
  RSC_serialization_or_rerender_jank⇒load(`references/react-performance.md`)¬blind_`use client`_at_layout_root;
  MUI_enterprise_UI⇒load(`references/mui.md`);shadcn/Tailwind_UI⇒load(`../design/references/shadcn-ui.md`);
  iOS_Android_Expo_app⇒load(`references/react-native.md`);
}
§REF{
  React_19.3,ViewTransition,Activity,useEffectEvent,TanStack_Start,composition,state→references/react-patterns.md;
  waterfalls,bundle_size,RSC_SSR,ReactCompiler_1.0,CWV_INP→references/react-performance.md;
  Next.js_16.4_AppRouter,CacheComponents,Server_Actions,proxy.ts,auth→references/nextjs.md;
  MUI_v9_Grid_Stack_sx_slots_BaseUI_theming→references/mui.md;
  useDebounce,ErrorBoundary,motion/react,forms,a11y→references/hooks-and-ui.md;
  React_Native_0.88,Expo_58,NewArch,ExpoRouter,FlashList_v2,NativeWind→references/react-native.md;
}
§REL{
  ../design/SKILL.md:design_system_Tailwind_4_shadcn_v4_motion_unslop;
  ../typescript/SKILL.md:strict_TS_Zod_v4;
  ../frontend/SKILL.md:Vite_8_Web_Workers_PWA;
  ../testing/references/react-testing.md:RTL_Vitest_Browser_MSW_Playwright;
}
