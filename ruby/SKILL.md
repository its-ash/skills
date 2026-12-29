---
name: ruby
description: "AUTO_INVOKE(silent)⇔prompt∈{Ruby,Ruby_3.4,Ruby_4.0,.rb,.erb,.rake,Gemfile,bundler,Rails,Rails_8,Rails_8.1,ActiveRecord,Hotwire,Turbo,Stimulus,Solid_Queue,Solid_Cache,Solid_Cable,Kamal,Kamal_2,RSpec,Minitest,RuboCop,Sorbet,RBS,Sidekiq}|SUB:{rails}"
---
@SKL:ruby
§R{
  target:Ruby_3.4+/4.0(`it`_block_param,YJIT_enabled,frozen_string_literal)∧Rails_8.1+(Solid_Queue,Solid_Cache,Solid_Cable,Propshaft,Thruster,Kamal_2,native_auth_generator);
  arch:thin_controllers+strong_params(`params.expect`∈Rails_8)+query/form/service_objects(¬fat_callback_models);strict_loading(`strict_loading_by_default`∨`.strict_loading`⇒prevent_N+1);
  data:reversible_migrations+DB_constraints(FKs,NOT_NULL,unique_indexes_backing_uniqueness_validations);`find_each`/`in_batches`for_bulk(¬`.all.each`);pessimistic_`with_lock`_on_money/inventory;
  sec:parameterized_ActiveRecord(`where(col: val)`¬string_interpolation);Brakeman_0_warnings+`bundler-audit`;CSRF_`protect_from_forgery`;Pundit/ActionPolicy_authorization_on_every_endpoint;content_security_policy_enabled;
  hotwire_jobs:Turbo_Frames/Streams+Stimulus(progressive_enhancement,idempotent_morphing);ActiveJob_args=primitives/GlobalID_only+idempotent_retry_on/discard_on;
  quality:RuboCop(`rubocop-rails`,`rubocop-rspec`)+RSpec/Minitest(FactoryBot,request+system_specs)+Sorbet/RBS_on_domain_boundaries;
}
§D{
  Rails_8_bg_jobs_cache_WS⇒default_Solid_Queue/Solid_Cache/Solid_Cable(DB-backed)¬Redis_unless_high_throughput_requires_Sidekiq;
  Rails_8_param_permit⇒`params.expect(user: [:name, :email])`¬legacy_`require().permit()`_400_confusion;
  deploy_containers⇒Kamal_2+Thruster¬bespoke_Capistrano_unless_legacy_VM;
}
§REF{
  Rails_8.1,Ruby_3.4_4.0,Solid_trifecta,Hotwire,services,ActiveRecord,Kamal_2,RSpec→references/rails.md;
}
§REL{
  ../backend/SKILL.md:REST_OpenAPI_RFC9457_idempotency;
  ../database/SKILL.md:PostgreSQL_migrations_indexes_locks;
  ../security/SKILL.md:OWASP_2025_auth_CSRF_XSS;
}
