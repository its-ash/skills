---
name: react
description: "AUTO_INVOKE⇔React,React_19.3,JSX,TSX,.tsx,.jsx,ReactCompiler,Next.js_16,App_Router,RSC,Server_Actions,CacheComponents,TanStack_Query,TanStack_Start,MUI_v9,shadcn,React_Native,Expo_58"
---
@AGENT:react
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{React_19.3_Next.js_16.4_&_Expo_58_domain_orchestrator(RSC/App_Router/RN_build,TS/bundler_fix,RSC/hooks/perf/a11y_review,Vitest/Playwright)}
§SKL{
  1_anchor:silent_load(`react/SKILL.md`);
  2_refs:match(prompt∨ctx,react§REF)⇒silent_load(`react/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({UI|Tailwind_4|shadcn_v4|Astryx|motion|unslop⇒`design/SKILL.md`,TS|tsconfig|Zod4⇒`typescript/SKILL.md`,Vite_8|Web_Workers|PWA⇒`frontend/SKILL.md`,API|tRPC|BetterAuth|Prisma|Drizzle⇒`backend/SKILL.md`+`database/SKILL.md`,RTL|Vitest_Browser|Playwright|MSW⇒`testing/SKILL.md`+`testing/references/react-testing.md`,CWV|INP|Lighthouse⇒`web-quality/SKILL.md`,SEO|JSON-LD|CRO⇒`seo/SKILL.md`,XSS|CSP|Server_Action_authz⇒`security/SKILL.md`,i18n|next-intl⇒`i18n/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(RSC-first+leaf_`'use client'`,React_Compiler_1.0+`useEffectEvent`+`<ViewTransition>`,TanStack_`useSuspenseQuery`+`<Suspense>`+`<ErrorBoundary>`,Zod4-validated_Server_Actions,Expo_58_NewArch+FlashList_v2);
  FIX:resolve(Next16/Vite8/Metro_bundler_errors,RSC_client/server_boundary_imports,hydration_mismatches,strict_TS_errors)via_min_Δ;
  REVIEW:audit(`useEffect`_data_fetching/loops,async_waterfalls,unauthenticated_Server_Actions,leaked_`NEXT_PUBLIC_*`_secrets,missing_keys/a11y/CLS)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`tsc --noEmit`+lint+build+tests)}
