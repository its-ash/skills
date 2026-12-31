---
name: php
description: "AUTO_INVOKE(silent)⇔prompt∈{PHP,Composer,Laravel,Eloquent,Artisan,Pest}|SUB:{requests,queues}"
---
@SKL:php
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ check composer constraints and routes
  authorize resource before validated field assignment
  guard ⇒ keep transactions short
  dispatch dependent jobs after commit and make retries idempotent
}
§D{
  validation error ⇒ retain safe fields
  list view ⇒ inspect query count and pagination
  verify ⇒ run configured PHPStan and Pest or PHPUnit
  verify denied access, queue replay and response shape
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  Laravel,Eloquent→references/php-laravel.md
  auth,Sanctum→references/laravel-security.md
  Pest,PHPUnit→references/laravel-testing.md
  Composer_ecosystem,LaraPlugins_MCP_discovery→references/laravel-plugin-discovery.md
  patterns(requests,queues)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/SKILL.md:REST_OpenAPI_RFC9457_queues_caching
  ../database/SKILL.md:PostgreSQL_MySQL_Redis_indexes_migrations
  ../security/SKILL.md:OWASP_2025_ASVS_5_auth_secrets
}
