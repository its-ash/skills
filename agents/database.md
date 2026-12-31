---
name: database
description: "Plan schema changes and tune queries"
---
@AGENT:database
§SKL{database/SKILL.md; load only relevant §REF and §REL}
§FLOW{
  inspect requested scope and project conventions; review ⇒ read-only unless fixes requested
  migration ⇒ estimate lock scope and backfill cost; query ⇒ compare plan estimates with representative cardinality
  check tenant boundaries and whether rollback remains possible after new writes
  report evidence and unverified risks
}
