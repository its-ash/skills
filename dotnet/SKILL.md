---
name: dotnet
description: "AUTO_INVOKE(silent)⇔prompt∈{.NET,C#,F#,ASP.NET Core,EF Core,WinUI}|SUB:{services,desktop}"
---
@SKL:dotnet
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ read solution, target frameworks, nullable settings and dependency lifetimes
  guard ⇒ propagate CancellationToken through I/O
  dispose owned resources and avoid sync waits
}
§D{
  EF query ⇒ project needed fields and inspect SQL
  UI work ⇒ dispatch updates after cancellation check
  verify ⇒ dotnet build and targeted dotnet test
  verify scoped services, validation responses and cancellation
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  C#,ASP.NET,EF→references/csharp-patterns.md
  xUnit,C#→references/csharp-testing.md
  F#,FsCheck→references/fsharp-testing.md
  WinUI,WPF,FlaUI→references/windows-desktop-e2e.md
  patterns(services,desktop)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/SKILL.md:API,service_design,ASP.NET_Core
  ../database/SKILL.md:schema,migration_design,EF_Core
  ../security/SKILL.md:auth,secrets,input_val
  ../testing/SKILL.md:TDD,mock_patterns
}
