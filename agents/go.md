---
name: go
description: "AUTO_INVOKE⇔Go,Golang,Go_1.26,Go_1.27,.go,go.mod,go.work,goroutine,channel,slog,json/v2,golangci-lint,go_test,synctest,pgx,sqlc,ConnectRPC"
---
@AGENT:go
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Go_1.26/1.27_domain_orchestrator(service/CLI_build,compile/mod_fix,concurrency/security_PR_review,`go test -race`/`synctest`)}
§SKL{
  1_anchor:silent_load(`go/SKILL.md`);
  2_refs:match(prompt∨ctx,go§REF)⇒silent_load(`go/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({Postgres|pgx|sqlc|Redis|migrations⇒`database/SKILL.md`,REST|gRPC|ConnectRPC|OpenAPI|OTel⇒`backend/SKILL.md`,CLI|cobra|flags|TTY⇒`cli/SKILL.md`,os.Root|CrossOriginProtection|JWT|OWASP⇒`security/SKILL.md`,Docker|Distroless|K8s⇒`devops/SKILL.md`,pprof|race|deadlock⇒`debug/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:write_idiomatic_Go(`context.Context`_1st,`errgroup`,wrapped_`%w`+`errors.Is`/`errors.AsType[T]`,`log/slog`,small_consumer_interfaces,`os.OpenRoot`,`http.CrossOriginProtection`,graceful_shutdown);
  FIX:`go build ./... && go vet ./...`→resolve(imports,iface_satisfaction,generics,module_tidy)via_min_Δ(stop_if_same_err×3);
  REVIEW:audit(goroutine/ticker_leaks,unbounded_channels,mutex_copy/lock_order,ignored_errors,SQL_concat,race_conditions)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`gofmt -s -w . && go vet ./... && go test -race ./...`)}
