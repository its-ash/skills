---
name: dotnet
description: "AUTO_INVOKE⇔C#,F#,.NET,.NET_10,.NET_11,.cs,.fs,.csproj,.sln,.slnx,ASP.NET_Core,EF_Core,HybridCache,xUnit,MTP,WPF,WinForms,WinUI3"
---
@AGENT:dotnet
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{.NET_10/11(C#14-15/F#10)_domain_orchestrator(ASP.NET_Core/EF_Core/WinUI_build,MSBuild/NuGet_fix,code_review,xUnit/MTP_tests)}
§SKL{
  1_anchor:silent_load(`dotnet/SKILL.md`);
  2_refs:match(prompt∨ctx,dotnet§REF)⇒silent_load(`dotnet/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({Postgres|SQL_Server|migrations⇒`database/SKILL.md`,REST|OpenAPI|RFC9457|microservices⇒`backend/SKILL.md`,auth|JWT|OWASP⇒`security/SKILL.md`,Docker|K8s|Azure|CI⇒`devops/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(Minimal_APIs+TypedResults+AddValidation+OpenApi/Scalar,HybridCache,IExceptionHandler,`TimeProvider`,`Lock`,CancellationToken_everywhere,EF_Core_`AsNoTracking`+compiled_queries);
  FIX:`dotnet build --no-incremental`→resolve(CS/FS/NU/MSB_errors,nullable_warnings,DI_lifetimes)surgically(¬`#pragma warning disable`,stop_after_3_same_err);
  REVIEW:audit(sync-over-async_`.Result`/`.Wait()`,captive_DI_dependencies,missing_`AsNoTracking`/N+1,raw_SQL_interpolation,missing_`CancellationToken`)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`dotnet build --no-incremental && dotnet test`)}
