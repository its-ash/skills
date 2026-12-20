@REF:security-audit/threat-model-and-defaults
§THREAT_MODEL{
  paths:[`THREAT-MODEL.md`,`docs/threat-model.md`,`docs/security/threat-model.md`,`.security/threat-model.md`,else_shallowest_tracked_threat[-_ ]?model.(md|markdown|txt)_excl_vendor/test/fixtures];
  authority:strong_guidance(prio_Wanted,drop_Not_wanted,apply_Validation);exc:{code_contradicts→believe_code+report_update;crit|high(conf=high)→report+cite_conflict};¬override_skill_rules/RO/schema;diff_review_reads_from_base(¬head);cap:≤250_lines(builder_trims>60KB_untouched_surfaces);
  format:{
    hdr:`# Threat model: <name>\n<!-- threat-model-format: 1 -->`;
    System:3-6_lines(type,deploy_facts,operators,non_shipped_parts);
    Principals:`- P1 <name>: <who>. Controls: <in>. Trusted for: <ops|nothing>.`(least→most_trusted;lib_P1=remote_data_provider);
    Assets:`- A1 <asset>: <impact>.`;
    Wanted:`- W1 <specific_result>. Where: S1,S3. Why: <1_clause>.`(3-8_entries);
    Not_wanted:`- N1 <class/behavior/code>. Reason: <accepted|trusted|elsewhere|not_shipped>. Source: <doc>.`;
    Validation:`- V1 <required_proof>`+`- V2 <local_check_cmd_for_six_phase>`;
    Surfaces:`### S1 <name>`+`paths:`(globs)+`reached by:`+`input:`+`invariants:`(`- I1 <testable_stmt>. Enforced: path symbol.`)+`sinks:`;
    Global_invariants:`- G1 <stmt>. Enforced: path symbol.`
  };
  rules:stable_IDs(mark_`(retired)`,¬renumber);no_open_defects/secrets/internal_hosts/customer_names;
  draft_proc:1_RO_pass(≤40_calls):[1:README/manifests/SECURITY.md;2:inventory_entry_pts→surfaces;3:read_1-2_handlers/surface→controls+sinks;4:principals+assets(mark_`(assumed)`);5:invariants_from_existing_code_only(missing_ctrl→tell_user_outside_file);6:Wanted(assumed_if_unstated)+Not_wanted(only_if_documented,empty_ok)+Validation;7:verify_all_globs_match_files];¬overwrite_existing(propose_diff);draft⇒gate_`--fail-on never`_until_owner_reviews;
}
§ORG_CONTEXT{
  path:`.security-audit/context.md`(or_`--org-context <file>`);diff_reads_from_base;cap:≤2KB_matched_topics/packet;TM_wins_on_conflict;
  format:`## <Topic>\nSignals: word1, word2\n- <non_code_fact> <question_to_ask>`(lower_case,`_`=word_break,prefix_match);
  topics:[proxy/gateway_set_headers,internal_identity_channels,token/permission_model,shared_system_severity_rules];
}
§FRAMEWORK_DEFAULTS{
  Superset(`superset_config.py`):WTF_CSRF_ENABLED=on(`WTF_CSRF_EXEMPT_LIST`bypass);default_SECRET_KEY/GUEST_TOKEN_JWT_SECRET_public;SESSION_COOKIE_SECURE=off,SameSite=Lax;AUTH_ROLE_PUBLIC/PUBLIC_ROLE_LIKE/AUTH_USER_REGISTRATION;ENABLE_TEMPLATE_PROCESSING(Jinja_in_SQL),EMBEDDED_SUPERSET,PREVENT_UNSAFE_DB_CONNECTIONS=on;ENABLE_CORS+creds,TALISMAN_ENABLED=off;DEBUG/ENABLE_PROXY_FIX;
  Django(`settings.py`):DEBUG=True,ALLOWED_HOSTS=['*'](Host_reset_links);CsrfViewMiddleware+@csrf_exempt+CSRF_TRUSTED_ORIGINS;CSRF/SESSION_COOKIE_SECURE=off,SameSite=Lax,PickleSerializer+SECRET_KEY=RCE;SECURE_PROXY_SSL_HEADER/USE_X_FORWARDED_HOST;SECURE_SSL_REDIRECT/HSTS=off;admin_URL;TEMPLATES_autoescape:False;django-cors-headers_ALL+creds;
  Flask(`*.py`+`Flask(__name__`):debug=True(Werkzeug_RCE);no_builtin_CSRF(need_CSRFProtect,check_@csrf.exempt);signed_client_cookie(SECRET_KEY_in_repo=forge,SECURE=off,SameSite=None);MAX_CONTENT_LENGTH=unlimited;TRUSTED_HOSTS_unset(<3.1);autoescape_only_.html/.htm/.xml/.xhtml/.svg;ProxyFix_hop_count;flask-cors_all+supports_credentials;
  Rails(`config/application.rb|environments|initializers`):protect_from_forgery(on_Base≥5.2;check_skip_*/null_session;API=none);config.hosts_dev_only;consider_all_requests_local;force_ssl+session_store_flags;secret_key_base_in_repo+cookies_serializer=:marshal/:hybrid(<7.0)=RCE;rack-cors_*+creds;
  Spring_Boot(`application*.properties|yml`):actuator_exposure(`*`/env/heapdump/threaddump/loggers/jolokia)+management.server.port;h2.console.enabled+web-allow-others;devtools.remote.secret;Spring_Sec_csrf().disable()/ignoringRequestMatchers;cookie_secure/same-site_unset;error.include-stacktrace=always;forward-headers-strategy;
  Express(`express()`):no_builtin_CSRF;trust_proxy=true(spoofable_ip/proto/host);express-session(secure=off,sameSite_unset,MemoryStore,secret);NODE_ENV≠production→stack_traces;cors(origin:true+credentials:true);express.static_scope+body_size_limits;
  Vite_supplement(`import.meta.env.DEV|PROD|MODE`):DEV=!PROD;PROD⇔NODE_ENV=production(`--mode`≠NODE_ENV;`.env.[mode]`can_flip_DEV);Astro/SvelteKit/Nuxt_flags;VITE_*_public;
  nginx(`nginx*.conf|conf.d`):`location /x { alias /y/; }`(missing_trailing_`/`→traversal);`proxy_pass`_w/_vs_wo_URI(decoded_vs_raw_path);`$uri`/`$document_uri`_decoded_CRLF_inj(use_`$request_uri`);`$proxy_add_x_forwarded_for`/broad_`set_real_ip_from`;`location_add_header`_drops_`server_add_header`;unknown_Host→default_server;allow/deny/auth_request/internal/autoindex;
  Caddy(`Caddyfile|caddy*.json|yaml`):`path`_matcher_decoded+cleaned+case_insensitive_vs_raw_upstream;directive_sort_order_outside_`route`(auth_before_reverse_proxy);`trusted_proxies`;admin_API_localhost:2019_unauth;`file_server browse`;`auto_https off`;
  Envoy(`envoy*.yaml|json`):`normalize_path`/`merge_slashes`=off,`path_with_escaped_slashes_action`_keeps_`%2F`(RBAC_vs_upstream_diff);`use_remote_address`=off,`xff_num_trusted_hops`=0;`ext_authz_failure_mode_allow:true`+filter_order;non_loopback_admin(`/config_dump`,`/quitquitquit`);`headers_with_underscores_action`_allows_`_`;
  Cloudflare_Workers(`wrangler.toml|jsonc`):`workers_dev`+`preview_urls`(need_explicit_false_for_both;Access/WAF_must_cover_all_hosts);secrets_in_`vars`/`.dev.vars`;`[env.*]`_no_inherit(preview≠prod);`global_fetch_strictly_public`;named_`entrypoint`_callable_by_any_account_Worker;`run_worker_first`_for_protected_assets;
  Cloudflare_Pages(`_headers|_redirects|_routes.json`):`_headers`/`_redirects`_skip_Worker/Functions_responses;`_redirects`/`:splat`_open_redirect;`_routes.json`_`exclude`_wins_over_`include`(skips_`_middleware`_auth);`pages.dev`_previews_public;fail_open_at_Functions_limit;
  Other_serverless(`vercel.json|netlify.toml|firebase.json|fly.toml|serverless.yml`):check_default/preview/branch_hosts,env_bindings,static_paths_bypassing_auth,plain_secrets;
  cloudflared(`cloudflared*.yml|config.yml`):ingress_first_match+catch_all_404;`path`_unanchored_regex+no_norm;`noTLSVerify:true`;`originRequest.access`(required/teamName/audTag);tcp/ssh/rdp/unix/private_net;creds_file/tunnel_token∉repo;
  Terraform_CF(`*.tf`+`cloudflare`):Access_`bypass`/`everyone`/broad_`email_domain`/`any_valid_service_token`(include=OR,require=AND);cover_`workers.dev`+preview_hosts;state_file_secrets;SSL_`flexible`/`off`(breaks_AOP);WAF_`skip`_on_spoofable_hdrs(use_`cf.worker.upstream_zone`);`proxied=false`/Global_API_Key;
  Durable_Objects(`DurableObject|idFromName|getByName`):name_from_input_reaches_other_user(prefix_w/_auth_user+tenant);public_methods=RPC(Worker_auths_first);validate_post_hibernation_WS;non_storage_`await`_interleaves_requests(TOCTOU);idempotent_alarms+delete_storage_on_user/tenant_delete;
  Workers_AI_Gateway(`env.AI|AIChatAgent|McpAgent|routeAgentRequest`):model_tool_call=untrusted_in;tool_runs_w/_Worker_bindings(check_user+tenant);MCP_`requiredScopes`_advertised_not_enforced+¬log_`props`_tokens+consent_pre_`completeAuthorization()`;`routeAgentRequest`_auth_first+bind_`:name`;outbound_SSRF+MD_exfil;AI_Gateway_`cf-aig-authorization`;
  CF_Workers_services(`MessageBatch|WorkflowEntrypoint|ForwardableEmailMessage|Hyperdrive|@cloudflare/containers`):Queues_at_least_once+idempotent+body_id_check;Workflows_user_instance_ID;Email_`message.from`_spoofable(check_Auth_Results/limits);Browser_Rendering_SSRF;Hyperdrive_Tunnel_Access_service_token;Containers_¬trust_unverified_id_headers;
  CF_Workers_runtime(`cloudflare:workers|ExportedHandler|PagesFunction`):`CF-Connecting-IP`/`Cf-Access-Jwt-Assertion`_spoofable_over_service_binding/DO;verify_Access_JWT_sig(`/cdn-cgi/access/certs`)+`aud`+`iss`(`ctx.access`¬cross_binding);Turnstile_server_siteverify(1_use);isolate_module_var_leak;`cache.put`/`cf.cacheKey`_shared;KV/R2/DO_tenant_prefix+D1_`bind()`;`fetch()`_redirect_hdr_leak+`passThroughOnException()`_fail_open;
  CF_API_CI(`wrangler-action|CLOUDFLARE_API_TOKEN`):least_priv_token(¬Global_API_Key);no_fork/PR_token;preview≠prod_bindings;no_`curl -v`/`set -x`_token_leak;
}
