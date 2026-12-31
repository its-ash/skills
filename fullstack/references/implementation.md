@REF:implementation
@PARENT:[fullstack](../SKILL.md)
§SCOPE{optional patterns for project setup and integration; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  first⇒detect(project_type)→pick(1_template@scaffolding.md);
  runtime:Node_26_LTS(Active)∨Node_24_LTS(Maint)∨Bun;¬Node_20(EOL_2026-04);
  default_stack:{UI:Next.js16(AppRouter,React19,Turbopack)+TS;API:ServerActions∨RouteHandlers∨Hono∨tRPC;DB:PostgreSQL_18/19+(Drizzle∨Prisma7);auth:BetterAuth∨Clerk;storage:R2/S3_presigned∨Supabase_Storage;cache:Valkey9∨Redis8};
  data_flow:client(RSC∨TanStackQuery∨tRPC)→boundary(validate+authz)→DAL/service(biz_logic)→ORM→PostgreSQL;
  ∀(req_body,ServerAction,env)⇒validate(Zod4∨Valibot∈StandardSchema;Py:Pydantic_v2)∧fail_fast(@t3-oss/env);
  authz⇒enforce@DAL+every_Action/Route(¬proxy.ts/middleware_only);sessions:HttpOnly+Secure+SameSite=Lax|Strict;
  passwords⇒Argon2id(OWASP:m≥19MiB,t≥2,p=1;lazy_rehash_legacy)∨managed_auth(¬new_bcrypt);
  errors⇒RFC_9457(`application/problem+json`:{type,title,status,detail})∧¬leak_stack∧log(Pino_JSON+redact+OTel_traceId);
  secrets∈secret_store/env∧commit(.env.example_only)∧¬commit(.env_to_pub_repo);
  queries⇒parameterized_only(Drizzle∨Prisma7_driver_adapter)∧schema⇒versioned_migrations(drizzle-kit∨prisma_migrate_deploy);
  sec:{mutations⇒CSRF+Origin_check;headers⇒nonce_CSP(¬unsafe-inline)+HSTS+nosniff;rate_limit⇒distributed(Valkey/Redis/edge¬in_mem);HTTPS_everywhere};
  billing⇒Stripe(verify_webhook_sig+idempotency_keys+async_event_store¬hand_rolled_billing);
  API_contract⇒OpenAPI(REST)∨tRPC/ServerFn_types(TS_monorepo)∨GraphQL_SDL;
  obs+perf⇒OTel_traces+health(/health/live,/health/ready)∧measure_before_opt(CWV,pg_stat_statements);
  list_resp⇒cursor_pagination∧explicit_field_select(¬SELECT_*);
  tooling⇒Biome2(fmt+lint;¬removed_`next lint`)∧Vitest5(unit/int)∧Playwright(E2E+sec_headers);
  CI_gate⇒biome/lint∧tsc_noEmit∧Vitest+Playwright∧img_build∧(audit+Trivy/Scout_scan);
}
§D{
  SaaS⇒Next.js16+BetterAuth/Clerk+PostgreSQL+Stripe_webhooks¬hand_rolled_auth_or_billing;
  type-safe_app_wo_RSC_magic⇒TanStackStart(createServerFn+Vite)¬forced_Next.js;
  content∨marketing_site⇒Astro5∨Next.js_static_export∨Nuxt4_generate¬unneeded_server_runtime;
  mobile_app⇒Expo_SDK58(ReactNative)∨Flutter¬web_wrapper_in_Next.js;
  API_only⇒Hono∨Fastify5∨Express5∨FastAPI¬full_Next.js_app;
  TS_ORM⇒Drizzle(SQL_perf,edge/serverless)⊕Prisma7(prisma.config.ts+driver_adapter)¬legacy_Prisma_Rust_engine;
  auth_choice⇒BetterAuth(self_hosted,own_DB,passkeys/orgs)⊕Clerk(turnkey_B2B_UI)¬Auth.js_legacy_new_builds;
  multi-package_repo⇒Turborepo2(tasks)+pnpm11/bun_workspaces¬copy-paste_shared_code;
  hosting_managed⇒Vercel⊕Cloudflare_Workers(OpenNext)⊕Railway/Render/Fly.io¬self-managed_VMs;
  hosting_self-hosted⇒Docker(`output:'standalone'`,non-root)+Uncloud/Compose/CloudRun⊕K8s(@scale)¬bare_npm_start;
  read-heavy_query⇒Valkey9/Redis8∨edge_cache(with_invalidation_plan)¬recompute_per_request;
  cacheable_Next16_UI⇒`cacheComponents:true`+`'use cache'`+`cacheLife`/`cacheTag`∨ISR¬uncached_SSR_per_req;
  heavy_client_cmp⇒`next/dynamic`∨`React.lazy`+`Suspense`¬main_bundle;
  Next16_req_intercept⇒`proxy.ts`(optimistic_routing/headers)¬deprecated_`middleware.ts`_or_auth_only_gate;
}
