---
name: database
description: "AUTO_INVOKE(silent)⇔prompt∈{SQL,PostgreSQL,MySQL,Redis,Prisma,Drizzle,schema migration}|SUB:{queries,migrations}"
---
@SKL:database
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ derive constraints and indexes from access paths
  bind values and scope tenant access
  guard ⇒ measure representative plans
  account for write cost, locks and cardinality
}
§D{
  live migration ⇒ expand → resumable backfill → verify → switch → retire after compatibility window
  verify ⇒ check old and new readers, concurrent writes and recovery on disposable data
  avoid executing writes for plan inspection
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  keys,constraints→references/schema-design.md
  Postgres,RLS→references/postgresql.md
  MySQL,InnoDB→references/mysql-patterns.md
  ClickHouse,OLAP→references/clickhouse.md
  Redis,Valkey→references/redis.md
  backfill,rollback→references/database-migration.md
  EXPLAIN,indexes→references/database-optimization.md
  Prisma→references/prisma.md
  Drizzle→references/drizzle-orm.md
  patterns(queries,migrations)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/SKILL.md:APIs,services_over_data_layer
  ../architect/SKILL.md:CQRS,event_sourcing,multi_tenancy
  ../backend/references/nestjs.md:NestJS_data_access,modules
  ../java/SKILL.md:JPA,Hibernate,MyBatis
  ../kotlin/SKILL.md:Exposed_ORM,HikariCP,Flyway
  ../security/SKILL.md:SQLi,RLS,secrets,TLS,least_privilege
}
