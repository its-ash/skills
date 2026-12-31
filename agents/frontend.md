---
name: frontend
description: "Diagnose browser rendering and build performance"
---
@AGENT:frontend
§SKL{frontend/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  separate bundler, network, main-thread and layout costs; identify first slow interaction
  compare production traces and transferred bytes on equivalent builds
  report evidence and unverified risks
}
