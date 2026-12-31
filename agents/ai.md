---
name: ai
description: "Trace agent runs and evaluate model changes"
---
@AGENT:ai
§SKL{ai/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  agent ⇒ inspect tool permissions, budget and stop reason; ML ⇒ trace dataset split, dtype, device and checkpoint
  replay a sanitized failure against baseline; isolate model variance from orchestration errors
  report evidence and unverified risks
}
