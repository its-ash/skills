---
name: go
description: "AUTO_INVOKE(silent)⇔prompt∈{Go,golang,go.mod,goroutines,go test,pprof}|SUB:{modules,concurrency}"
---
@SKL:go
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ match module Go version
  propagate context and wrap errors for errors.Is and As
  guard ⇒ assign goroutine owner, exit signal and join path
  bound queues and close resources
}
§D{
  consumer exits early ⇒ unblock senders on cancellation
  timeout ⇒ stop downstream work
  verify ⇒ gofmt changed files, go vet and go test affected packages
  concurrent path ⇒ go test -race where supported
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  errors,concurrency→references/golang-patterns.md
  race,fuzz,bench→references/golang-testing.md
  services,profiling→references/production-stack.md
  patterns(modules,concurrency)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/SKILL.md:API_design,resilience,service_boundaries
  ../database/SKILL.md:SQL_schema,indexes,migrations,Postgres
  ../web-quality/references/performance.md:web_perf,CoreWebVitals
  ../testing/SKILL.md:test_structure,TDD
  ../devops/references/docker.md:Dockerfile_opt,container_security
  ../security/SKILL.md:secrets,auth,input_val,injection
}
