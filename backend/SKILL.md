---
name: backend
description: "AUTO_INVOKE(silent)⇔prompt∈{API,REST,GraphQL,gRPC,Node.js,Bun,Django,FastAPI,queues,realtime}|SUB:{services,sync}"
---
@SKL:backend
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ trace request → authorization → transaction → response
  validate tenant and input at entry
  guard ⇒ preserve wire contracts
  return stable error codes, field paths and safe request IDs
}
§D{
  timeout after write ⇒ deduplicate by scoped operation key before retry
  bound deadlines
  verify ⇒ exercise denied access, duplicate delivery and stale client
  check API schema and affected integration suite
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  services,queues→references/service-architecture.md
  REST,GraphQL,gRPC→references/api-design.md
  OpenAPI,AsyncAPI_3,protobuf,type_gen→references/contract-first.md
  Result_types,RFC9457,retries_jitter(TS,Py,Go)→references/error-handling.md
  Node_26_LTS_rules,supply_chain,PM2,Makefile→references/node-runtime.md
  Node setup→references/node-project-setup.md
  Express_5,Fastify_5,Hono_layers_Standard_Schema→references/nodejs-patterns.md
  Bun,Bun.serve/sql/redis/S3,workspaces→references/bun.md
  NestJS_12_ESM_DI_guards_pipes_Prisma→references/nestjs.md
  FastAPI_Pydantic_v2_SQLAlchemy_2_async→references/fastapi.md
  Django,DRF,Celery→references/django.md,references/django-celery.md,references/django-security.md,references/django-testing.md
  Postgres_RLS_Prisma_7_multi_tenant→references/saas-multi-tenant.md
  Lambda_Node24_Py314_CF_Workers_Azure→references/serverless.md
  Firebase_13_Functions_v7_Firestore_DataConnect→references/firebase-backend.md
  API_connectors,Mailtrap_email,SHA256_cache→references/api-connector-builder.md,references/mailtrap-email-integration.md,references/content-hash-cache-pattern.md
  realtime_sync_CRDT_fanout_rules→references/realtime-architecture.md,references/sync-engines-and-crdts.md,references/transport-and-fanout.md
  patterns(services,sync)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../database/SKILL.md:Postgres_18,MySQL,Redis,ClickHouse,Prisma,Drizzle
  ../security/SKILL.md:OAuth_PKCE,Passkeys,OWASP_2025,RLS
  ../devops/SKILL.md:Docker,K8s,Cloudflare_Workers,OTel
  ../php/SKILL.md:PHP_8.5_Laravel_12
  ../ruby/SKILL.md:Ruby_3.4_Rails_8.1
}
