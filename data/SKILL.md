---
name: data
description: "AUTO_INVOKE(silent)⇔prompt∈{Iceberg,dbt,CDC,Kafka,Flink,Airflow,Dagster}|SUB:{pipelines,backfills}"
---
@SKL:data
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ define row grain, event time, keys, schema and freshness contract
  guard ⇒ separate ingestion lag from missing events
  surface stale data to consumers
}
§D{
  late or duplicate event ⇒ replay bounded window with stable merge keys and checkpoints
  verify ⇒ compare counts, totals and watermarks before and after replay
  include deletes and schema changes
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  Iceberg,dbt,contracts→references/lakehouse-and-dbt.md
  CDC,Flink,Airflow→references/streaming-cdc-and-orchestration.md
  patterns(pipelines,backfills)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../database/SKILL.md:OLTP_OLAP_ClickHouse_Postgres_partitioning
  ../ai/references/ml-production-overview.md:Polars_DuckDB_Iceberg_feature_ETL
  ../devops/references/sre-overview.md:SLOs_freshness_alerts_runbooks
}
