---
name: cpp
description: "Resolve C++ build and lifetime issues"
---
@AGENT:cpp
§SKL{cpp/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  classify configure, compile, link or runtime failure; reproduce with target preset and first diagnostic
  review ownership across callbacks, ABI and teardown before rerunning affected target
  report evidence and unverified risks
}
