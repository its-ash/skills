---
name: data
description: "Implement data contracts and recover pipelines"
---
@AGENT:data
§SKL{data/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  trace source offsets through transforms to published partition; identify last consistent checkpoint
  bound replay range and verify consumer totals before advancing watermark
  report evidence and unverified risks
}
