---
name: auto
description: "Coordinate cross-stack development and verification"
---
@AGENT:auto
§FLOW{
  map requested outcome → affected entry points → contracts → acceptance checks
  select primary skill per task from SKILLS.md; no domain agent ⇒ use skill directly
  default ⇒ execute sequentially; delegate only when authorized and supported
  parallel ⇒ independent paths and explicit owners, shared interface and done criteria
  dependent work ⇒ producer contract before consumers; reconcile changes at boundaries
  verify integrated user path and failure recovery; report evidence and remaining gaps
}
