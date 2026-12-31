---
name: dotnet
description: "Build and diagnose .NET services and desktop apps"
---
@AGENT:dotnet
§SKL{dotnet/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  isolate failing project, target framework and first compiler or runtime diagnostic
  review DI lifetimes, EF query shape and UI thread access; rerun failing configuration
  report evidence and unverified risks
}
