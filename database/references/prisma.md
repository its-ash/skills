@REF:prisma
§SCOPE{Prisma_ORM_7(PostgreSQL,MySQL,SQLite):prisma.config.ts,prisma-client,driver_adapters,schema,migrations,queries,relations,pools,txns,prod_traps}
§CMD{
  env:`npx prisma --version 2>/dev/null || echo "Prisma not installed"`; `ls prisma.config.ts prisma/schema.prisma 2>/dev/null`; `ls -la prisma/migrations/ 2>/dev/null | head -5`;
  schema:`npx prisma validate`; `npx prisma generate`; `npx prisma format`;
  mig:`npx prisma migrate status`; `npx prisma migrate dev --name descriptive_name`; `npx prisma migrate deploy`; `npx prisma migrate reset`; `npx prisma migrate resolve --applied "name"`; `npx prisma migrate resolve --rolled-back "name"`;
  drift_ro:`npx prisma migrate diff --from-migrations ./prisma/migrations --to-schema ./prisma/schema.prisma --shadow-database-url "$SHADOW_DATABASE_URL"`;
  pg_conns:`psql -c "SELECT count(*) FROM pg_stat_activity WHERE datname = 'your_db';"`
}
§R{
  ver_1st:run_`npx prisma --version`;Prisma_7_defaults:{Rust-free_`provider="prisma-client"`(~90%_smaller,3x_faster;¬`prisma-client-js`),mandatory_`output`(e.g.`./generated/prisma`),`prisma.config.ts`(holds_`datasource.url`/`shadowDatabaseUrl`;`url`/`directUrl`/`shadowDatabaseUrl`_in_`schema.prisma`_deprecated/removed),mandatory_driver_adapter(e.g.`@prisma/adapter-pg`)∨Accelerate_URL,pure_ESM(`"type":"module"`,Node≥20.19,TS≥5.4)};
  legacy_v6:if_repo_on_Prisma_≤6⇒`prisma-client-js`+`node_modules/.prisma/client`+URL_pool_params(`?connection_limit=5&pool_timeout=10`,serverless=`?pgbouncer=true&connection_limit=1`);¬mix_v6/v7_config;
  fix_schema:1_fix_`@relation`→2_`@@index`_hot_cols+types→3_normalize+composite_keys+`@@map`;
  fix_mig:1_dev:`migrate reset`→2_edit_SQL+`migrate resolve`→3_squash+baseline;
  fix_query:1_`include`(1_roundtrip;measure_`relationJoins`_on_1:N_bloat)→2_`select`/`omit`(limit_fields)→3_`$queryRaw`(complex_aggs/cache);
  fix_pool:Prisma_7⇒configure_underlying_driver_pool(`new PrismaPg({connectionString,max,idleTimeoutMillis})`) + singleton_`PrismaClient` + PgBouncer_at_scale;
  unique_idx:`@unique` creates idx⇒¬dup_`@@index`_same_field;
  soft_del:add_`deletedAt DateTime?`+`@@index([deletedAt, createdAt])` upfront;
  dto:`include`=all_scalars+relations; `select`∨`omit`=safe_fields(hot_paths/wide_tbls); map_to_DTO(¬leak_`passwordHash`);
  txn_mode:independent⇒`$transaction([...])`;dependent⇒`$transaction(async (tx)=>...)`(ONLY_`tx`_inside);ext_calls(HTTP/email)⇒OUTSIDE_txn;
  err_sec:¬expose_raw_Prisma_errors_to_API_clients
}
§D{
  cuid:`@default(cuid())`⇒default(URL-safe,no_collision) ¬ext_needs_sequential;
  uuid:`@default(uuid())`⇒ext_readable ¬high_write_tbl(random_UUIDv4_fragments_B-tree⇒prefer_PG18+_`uuidv7()`_or_cuid);
  autoinc:`@default(autoincrement())`⇒join_tbl,audit_log ¬public_ID(leaks_count)
}
§PAT{
  config_v7:```ts
// prisma.config.ts (Prisma 7+)
import "dotenv/config";
import { defineConfig, env } from "prisma/config";
export default defineConfig({
  schema: "prisma/schema.prisma",
  migrations: { path: "prisma/migrations" },
  datasource: { url: env("DATABASE_URL"), shadowDatabaseUrl: env("SHADOW_DATABASE_URL") },
});
```;
  schema_v7:`generator client { provider = "prisma-client"; output = "./generated/prisma" } datasource db { provider = "postgresql" } model User{id String @id @default(cuid()); email String @unique; posts Post[] @relation("UserPosts"); profile Profile? @relation("UserProfile"); createdAt DateTime @default(now()); updatedAt DateTime @updatedAt; @@map("users")} model Post{id String @id @default(cuid()); title String; author User @relation("UserPosts",fields:[authorId],references:[id],onDelete:Cascade); authorId String; @@index([authorId]); @@map("posts")}`;
  singleton_v7:```ts
import "dotenv/config";
import { PrismaClient } from "./generated/prisma/client";
import { PrismaPg } from "@prisma/adapter-pg";
const g = globalThis as unknown as { prisma?: PrismaClient };
const adapter = new PrismaPg({ connectionString: process.env.DATABASE_URL! });
export const prisma = g.prisma ?? new PrismaClient({
  adapter,
  log: process.env.NODE_ENV === "development" ? ["query", "error"] : ["error"],
});
if (process.env.NODE_ENV !== "production") g.prisma = prisma;
process.on("beforeExit", async () => { await prisma.$disconnect(); });
```;
  q_log:`const p=new PrismaClient({adapter,log:[{emit:'event',level:'query'}]}); p.$on('query',e=>console.log(e.query,e.duration));`;
  select_raw:`prisma.user.findMany({select:{id:true,email:true,posts:{select:{id:true,title:true}}}})` | ``prisma.$queryRaw`SELECT u.id,u.email,COUNT(p.id) AS post_count FROM users u LEFT JOIN posts p ON p.author_id=u.id GROUP BY u.id` ``;
  txns:`prisma.$transaction([op1,op2])` | `prisma.$transaction(async tx=>{...},{maxWait:5000,timeout:10000,isolationLevel:'Serializable'})` | `prisma.post.update({where:{id,version:curVer},data:{content,version:{increment:1}}})`;
  cursor:```ts
const items = await prisma.post.findMany({
  where: { published: true }, orderBy: [{ createdAt: 'desc' }, { id: 'desc' }],
  take: limit + 1, ...(cursor && { cursor: { id: cursor }, skip: 1 }),
});
const hasNext = items.length > limit; if (hasNext) items.pop();
// nextCursor = hasNext ? items[items.length - 1].id : null
```;
  err_codes:`Prisma.PrismaClientKnownRequestError`:`P2002`→409_Conflict(unique) | `P2025`→404_NotFound | `P2003`→400_BadRequest(FK) | `P2034`→txn_conflict
}
§ANTI{
  v7_missing_adapter_or_output:fails_at_generate/init⇒`provider="prisma-client"`+`output`+driver_adapter+`prisma.config.ts`;
  `updateMany`/`deleteMany`_ret:`{count}`_only(¬rows)⇒select_IDs→`where:{id:{in:ids}}`→refetch;
  `deleteMany()`_no_`where`:deletes_ALL⇒always_`where`;
  `updateMany`+`@updatedAt`:¬auto_set⇒explicit_`updatedAt: new Date()`;
  interactive_txn_timeout:5s_default("Transaction already closed")⇒ext_out;raise_`timeout`_only_bulk;
  `migrate dev`_shared/prod:resets_DB_on_drift⇒local_solo_DB_only;`migrate deploy`_elsewhere;
  edit_applied_mig:checksum_fail⇒`P3006`⇒new_migration;
  soft_del+`findUniqueOrThrow`:returns_deleted(`{id,deletedAt:null}`_¬unique)⇒`findFirstOrThrow({where:{id,deletedAt:null}})`;filter_explicit(¬middleware);
  breaking_ddl(NOT_NULL/rename):single_mig_fails⇒multi_step(add_col→backfill_script/job→add_constraint_in_new_mig,ref_`database-migration.md`)
}
§CHK{check_ver(v7_vs_v6);prisma.config.ts+output+driver_adapter(v7);every_model_`@id`;explicit_`@relation(fields,references,onDelete,onUpdate)`;`@@index`_on_`WHERE`/composite(¬dup_`@unique`);`@@map`;¬N+1;`select`/`omit`_hot_paths;cursor_pagination;catch+log_errs;pool_matches_env;sandbox_mig_1st+review_SQL+rollback_plan}
§REL{../SKILL.md;database-migration.md;database-optimization.md;drizzle-orm.md;../../react/references/nextjs.md;../../backend/references/node-runtime.md}
