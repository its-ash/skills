@REF:implementation
@PARENT:[php](../SKILL.md)
§SCOPE{optional patterns for requests and queues; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  target:PHP_8.4+/8.5(`declare(strict_types=1)`,property_hooks,asymmetric_visibility,readonly_classes,enums,match,pipe_operator_8.5)∧PER-CS_2.0;
  laravel:Laravel_12/13_streamlined_layout(`bootstrap/app.php`for_middleware/exceptions/routing;¬legacy_`Http/Kernel.php`);
  arch:thin_controllers+FormRequest_validation+Action/Service_classes+DTOs;API_Resources_for_serialization;strict_Eloquent(`Model::shouldBeStrict(!app()->isProduction())`⇒blocks_lazy_loading_N+1,silently_discarded_attrs,missing_attrs);
  sec:Eloquent_bindings(¬raw_interpolated_`DB::raw`/`whereRaw`);mass_assignment(`$fillable`,¬`$guarded=[]`_on_user_input);Policies/Gates_on_every_action;Sanctum(SPA/mobile)/Passkeys/Passport;signed_webhooks+rate_limiting;
  async_ops:queued_jobs(`ShouldQueue`,`ShouldBeUnique`,explicit_`$tries`/`$timeout`/`backoff()`,idempotent_`handle()`)via_Horizon/Redis;transactions_use_`DB::transaction`+`afterCommit()`;
  quality:PHPStan(Larastan_level≥8)∨Psalm+Pint(PER-CS)+Pest_5/PHPUnit_13(`RefreshDatabase`/`LazilyRefreshDatabase`,factories,Http/Bus/Queue/Mail_fakes);
}
§D{
  SPA_or_first_party_token_auth⇒Laravel_Sanctum¬full_OAuth2_Passport;third_party_OAuth_clients⇒Passport;
  N+1_or_heavy_list⇒`with()`_eager_load+cursor_pagination(`cursorPaginate`)¬unbounded_`all()`_or_lazy_loop;
  financial_or_state_mutation⇒Action_class+`DB::transaction`+`lockForUpdate()`¬eloquent_hooks_side_effects;
  package_search⇒check_Composer+LaraPlugins(`laravel-plugin-discovery.md`)¬hand_roll_existing_ecosystem_pkg;
}
