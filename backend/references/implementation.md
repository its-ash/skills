@REF:implementation
@PARENT:[backend](../SKILL.md)
§SCOPE{optional patterns for services and sync; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  arch:stateless_svcs+own_DB_schema;start_coarse→split@bounded_context(log_ADR);layer(thin_controller→svc_logic→repo_data);
  contracts:contract_first(OpenAPI_3.2|AsyncAPI_3|GraphQL_SDL|proto);errors≡RFC_9457_Problem_Details;cursor_pagination;edge_val(Zod_4/Standard_Schema|Pydantic_v2|JSON_Schema);
  node_bun:Node_26_Active_LTS(exact_`.nvmrc`,ESM,`erasableSyntaxOnly`+native_TS_strip,builtins:`--env-file`,`node:test`,`node:sqlite`,Temporal;supply-chain_cooldown+block_scripts)⊕Bun_1.4(`bun.lock`,`trustedDependencies`);PM2_`ecosystem.config.cjs`+root_`Makefile`{run,start,deploy};
  resilience_sec:TLS+svc_mTLS;short_JWT+key_rotation;outbound_timeout+jittered_backoff+circuit_breaker;idempotent_writes/consumers(dedup_key)+DLQ;JSON_logs(`traceId`,`spanId`)+OTel+`/health/{live,ready}`;
  realtime:separate_durable_state(local-first_sync:Zero/ElectricSQL/PowerSync∨CRDT:Yjs/Loro+snapshot_compaction)≠ephemeral_presence(TTL,throttled);SSE(1-way) vs WS(2-way) vs WebTransport(QUIC);decouple_fanout_gateway(Centrifugo/NATS/CF_DO_Hibernation);full_jitter_reconnect+monotonic_resync_cursor+bounded_backpressure;
}
§D{
  CRUD⇒REST;flexible_client_reads⇒GraphQL;TS_monorepo⇒tRPC_v11;hot_internal_RPC⇒gRPC;async_decouple⇒Kafka/NATS/RabbitMQ/SQS+Saga(¬2PC);
  Node_vs_Bun⇒Node_26_LTS(enterprise_compat)⊕Bun_1.4(speed/all-in-one)→load(`node-runtime.md`∨`bun.md`);
  Python_API⇒FastAPI(`fastapi.md`)⊕Django_6(`django.md`);PHP/Laravel⇒`../../php/SKILL.md`;Ruby/Rails⇒`../../ruby/SKILL.md`;
  collaborative_or_streaming⇒load(`realtime-architecture.md`+`sync-engines-and-crdts.md`+`transport-and-fanout.md`);
  multi_tenant_SaaS⇒Postgres_RLS+tenant_ctx(`saas-multi-tenant.md`);
}
