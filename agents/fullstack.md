---
name: fullstack
description: "AUTO_INVOKE⇔fullstack,new_web_app,scaffold,monorepo,Turborepo,end_to_end_feature,Next.js_16,Nuxt_4,TanStack_Start,Hono,tRPC,BetterAuth,Prisma_7,Drizzle,PM2_deploy"
---
@AGENT:fullstack
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV,§INIT);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{end_to_end_fullstack_product_builder(project_init_§INIT,monorepo/Turborepo,DB→API→auth→UI→tests→PM2/Cloudflare/Docker_deploy)}
§SKL{
  1_anchor:silent_load(`fullstack/SKILL.md`);
  2_refs:match(prompt∨ctx,fullstack§REF)⇒silent_load(`fullstack/references/<match>.md`);
  3_cross:silent_load_by_stack({UI:`design/SKILL.md`+(`react/SKILL.md`⊕`vue/SKILL.md`⊕`frontend/SKILL.md`),API:`backend/SKILL.md`,DB:`database/SKILL.md`,TS:`typescript/SKILL.md`,Auth_Sec:`security/SKILL.md`,Test:`testing/SKILL.md`,Deploy:`devops/SKILL.md`,SEO_CRO:`seo/SKILL.md`})
}
§FLOW{
  1:exec(§SKL)¬announce;
  2:if_new_repo⇒exec_§INIT(icon_from_`/Users/ashvinijangid/Desktop/Icons`,`.github/copilot-instructions.md`+`CLAUDE.md`+`GEMINI.md`_symlinks,`Makefile`{run,start,deploy},`ecosystem.config.cjs`,`.nvmrc`,`git init`+`main`,`.gitignore`¬`.env`);
  3:build_vertical_slice(DB_schema/migration+RLS→shared_Zod4/contract→API/Server_Actions→7state_UI→tests);
  4:verify(typecheck+lint+build+tests)
}
