---
name: fullstack
description: "AUTO_INVOKE(silent)⇔prompt∈{fullstack,stack selection,scaffold,monorepo,end-to-end feature}|SUB:{project setup,integration}"
---
@SKL:fullstack
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ detect workspace, lockfile and deployment target
  reuse stack for one complete user journey
  guard ⇒ map UI → request → server authorization → storage → response with shared validation contract
}
§D{
  partial failure ⇒ retain edits, prevent duplicate submission and reconcile stale client state
  verify ⇒ follow persisted change through reload
  check denied access, field errors and deployment order across layers
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  stack,monorepo→references/scaffolding.md
  hosting,CI→references/deployment.md
  patterns(project setup,integration)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../design/SKILL.md:UI,layout,spacing,cards,forms,tokens,a11y
  ../frontend/SKILL.md:React19,Next16,TanStack,Vue,Nuxt4,Astro
  ../react/references/nextjs.md:Next16_AppRouter,CacheComponents,proxy.ts
  ../backend/SKILL.md:API_design,Hono,Fastify,FastAPI,RFC9457,resilience
  ../backend/references/node-runtime.md:Node26_LTS,Bun,pnpm11,supply_chain,PM2
  ../database/SKILL.md:schema,PostgreSQL,migrations,Prisma,Drizzle,Redis
  ../typescript/SKILL.md:TS_strict,Zod4,StandardSchema,monorepo_tsconfig
  ../devops/SKILL.md:CI/CD,Docker,Kubernetes,Cloudflare,OTel
  ../security/SKILL.md:auth,Argon2id,CSRF,CSP,OWASP,secrets
  ../testing/SKILL.md:Vitest,Playwright,TDD,browser_qa
  ../architect/SKILL.md:bounded_contexts,ADR,modular_monolith
}
