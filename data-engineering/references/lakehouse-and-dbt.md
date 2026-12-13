@REF:lakehouse-and-dbt
§REL{../SKILL.md:parent;./streaming-cdc-and-orchestration.md:CDC_Flink_Dagster_Airflow3}
§WHEN{Apache_Iceberg_v3,Deletion_Vectors,Row_Lineage,VARIANT,Polaris,Unity_Catalog,Nessie,compaction,WAP,medallion,dbt_Fusion,Semantic_Layer,data_contracts,Soda,Great_Expectations}
§PAT:ICEBERG_V3{
  deletion_vectors:Puffin-backed_Roaring_bitmaps_replace_multiple_positional_delete_files_per_data_file⇒1_DV_per_file,O(1)_merge-on-read_lookups,dramatically_faster_CDC_upserts/GDPR_deletes;
  row_lineage:table-managed_immutable`_row_id`+`_last_updated_sequence_number`_preserved_across_compactions⇒enables_fast_incremental_materialized_views_and_downstream_CDC_without_full_diffs;
  variant_type:binary_semi-structured`VARIANT`_column_with_automatic_shredding_into_typed_Parquet_sub-columns⇒JSON_flexibility_with_columnar_predicate_pushdown_and_zero_schema_explosion;
  extra_v3:nanosecond_timestamps,geospatial(`geometry`/`geography`),default_column_values,and_encryption_metadata;
  catalogs:Iceberg_REST_Catalog_protocol_is_universal_interface(Apache_Polaris_open_RBAC+credential_vending,Unity_Catalog_OSS/Databricks,Project_Nessie_Git-like_branch/tag_isolation);deprecate_Hive_Metastore;
  wap_pattern:Write-Audit-Publish_using_Iceberg_table_branches(`CREATE BRANCH audit_run`)→write_batch→run_DQ_checks→`fast_forward('main','audit_run')`_atomically(zero_dirty_reads)
}
§PAT:TABLE_MAINTENANCE{
  small_files:streaming_commits_create_thousands_of_tiny_Parquet_files⇒run_async`rewrite_data_files`(target_128-512MB,sort/Z-order_on_join+filter_keys);
  metadata_hygiene:run`rewrite_manifests`+`expire_snapshots`(retain_7d_time-travel)+`remove_orphan_files`(older_than_3d_to_avoid_in-flight_writer_race);
  hidden_partitioning:define_transforms(`days(event_ts)`,`bucket(64,tenant_id)`)_in_metadata;evolve_partition_spec_without_rewriting_historical_files
}
§PAT:MEDALLION_AND_DBT{
  bronze:immutable_raw_landing(exact_source_payload+`_ingested_at`,`_source_file`,`_batch_id`);partition_by_ingestion_date;never_transform_in_place;
  silver:deduplicated,typed,schema-enforced,PII-masked/tokenized,SCD_Type_2_history(`dbt snapshot`/Iceberg_merge);conformed_business_entities;
  gold:dimensional_star_schemas(facts/dims),wide_OBTs_for_BI,point-in-time_ML_feature_tables;strictly_governed_by_contracts;
  dbt_fusion:Rust-based_dbt_engine_with_static_SQL_compilation,real-time_IDE_type-checking,and_state-aware_execution(skips_unchanged_upstream_models_automatically);
  incremental:prefer`incremental_strategy='microbatch'`(time-partitioned_atomic_replace)_or`merge`_with_unique_key+partition_filter;ALWAYS_include`is_incremental()`lookback_buffer_for_late_arrivals;
  semantic_layer:centralize_KPIs(revenue,retention,MRR)_in_MetricFlow/dbt_Semantic_Layer_so_BI,notebooks,and_AI_analysts_query_identical_SQL_definitions
}
§PAT:DATA_CONTRACTS_AND_DQ{
  dbt_contracts:set`config(contract={'enforced':true})`on_public/Gold_models(enforces_column_names,data_types,constraints_at_build_time)+`access:public`+model_versions(`v1`/`v2`_for_breaking_changes);
  dq_stack:shift-left_dbt_unit_tests(mock_inputs_for_complex_SQL)+schema_tests(`not_null`,`unique`,`relationships`,`accepted_values`)+Soda_Core/SodaCL_or_Great_Expectations_for_distribution/drift/volume_anomalies;
  quarantine:route_failing_rows_to`<table_name>_quarantine`_with_failure_reason+alert_producer;never_silently_drop_or_coerce_invalid_financial/clinical_records
}
§EDGE{
  orphan_cleanup_race:running`remove_orphan_files`_with_window<longest_active_write_job_deletes_uncommitted_files⇒always_set_retention≥24-72h;
  schema_evolution_trap:dropping/renaming_columns_in_Gold_breaks_downstream_BI/ML⇒use_expand-contract_and_dbt_model_versioning_with_deprecation_window;
  incremental_drift:full-refresh_vs_incremental_divergence⇒periodically_validate_checksums_and_test_idempotency_by_running_incremental_model_twice_on_same_window
}
§CHK{
  [ ]Iceberg_v3_Deletion_Vectors+Row_Lineage_enabled_on_mutable_tables
  [ ]Automated_compaction,snapshot_expiration,and_orphan_cleanup_scheduled
  [ ]Bronze_immutable,Silver_conformed,Gold_contract-enforced
  [ ]WAP_branching_used_for_high-impact_batch_publishes
  [ ]KPIs_defined_once_in_Semantic_Layer_with_CI_unit+DQ_tests
}
