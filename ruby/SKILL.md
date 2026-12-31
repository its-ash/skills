---
name: ruby
description: "AUTO_INVOKE(silent)⇔prompt∈{Ruby,Rails,ActiveRecord,Hotwire,Sidekiq,RSpec}|SUB:{web requests,jobs}"
---
@SKL:ruby
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ read Gemfile.lock and app conventions
  scope records by actor and permit explicit fields
  guard ⇒ enforce database invariants
  enqueue after commit and make jobs safe to replay
}
§D{
  Turbo validation failure ⇒ render errors with retained values
  collection ⇒ check N+1 queries
  verify ⇒ use bundle exec with configured RSpec or Rails checks
  verify authorization, rollback and job retry
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  Rails,Hotwire,jobs→references/rails.md
  patterns(web requests,jobs)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/SKILL.md:REST_OpenAPI_RFC9457_idempotency
  ../database/SKILL.md:PostgreSQL_migrations_indexes_locks
  ../security/SKILL.md:OWASP_2025_auth_CSRF_XSS
}
