@REF:observability
§CORE{
  pillars:{Metrics(time:Prometheus_3[OTLP],Mimir,VictoriaMetrics,Datadog,CloudWatch);Logs(events+ctx:Loki,ELK,Datadog_Logs);Traces(cross_svc:Tempo,Jaeger,AWS_X-Ray,Datadog_APM);Profiles(OTel_4th_signal:continuous_eBPF_CPU/mem_profiling→Pyroscope,Parca,Datadog_Prof_correlated_via_`trace_id`/`span_id`);SLI/SLO(targets:dashboards,MWMBR_burn_rate_alerts);Alerting(Unified_Alerting,PagerDuty,Datadog_monitors)};
  principles:{RED(svc:Rate,Errors,Duration);USE(res:Utilization,Saturation,Errors);Hierarchy(stat→trends→tables);Signal_to_Noise(¬high_cardinality);Obs_as_Code(VCS:dashboards,alerts,OTel_collector,Weaver_semconv)};
  otel_prom3:OTel_Collector(unified_pipeline:metrics,logs,traces,profiles)→Prometheus_3(`--web.enable-otlp-receiver`,in_tree_OTLP_translation,low_mem/CPU)+Loki+Tempo+Pyroscope;
  otel_weaver:OpenTelemetry_Weaver(`weaver registry check`+`weaver registry live-check`+`weaver registry generate`)⇒CI_schema_validation_and_linting_against_OTel_semconv_registries(blocks_attribute_name/type_drift_and_high_cardinality_leaks_before_merge)
}
§SLO_MWMBR{
  pattern:Multi-Window_Multi-Burn-Rate(Google_SRE_workbook)⇒require_BOTH_long_and_short_window_burn_to_alert(fast_detection+fast_reset,eliminates_flapping_and_alert_fatigue);
  tiers(30d_SLO_error_budget):{
    page_fast:14.4x_burn(2%_budget_in_1h)⇒`long=1h ∧ short=5m`(severity:critical/page);
    page_slow:6x_burn(5%_budget_in_6h)⇒`long=6h ∧ short=30m`(severity:critical/page);
    ticket_med:3x_burn(10%_budget_in_24h)⇒`long=24h ∧ short=2h`(severity:warning/ticket);
    ticket_low:1x_burn(10%_budget_in_3d)⇒`long=3d ∧ short=6h`(severity:info/ticket)
  }
}
§FINOPS_FOCUS{
  schema:FinOps_FOCUS_v1.3-1.5(unified_open_billing_schema_across_AWS/GCP/Azure/SaaS/AI:standardized_`BilledCost`,`EffectiveCost`,`ServiceCategory`,`ResourceId`,`Tags`,allocation_rules);
  ai_unit_econ:emit_OTel_`gen_ai.usage.input_tokens`,`gen_ai.usage.output_tokens`,`gen_ai.usage.cache_read.input_tokens`,`gen_ai.usage.cache_creation.input_tokens`,`gen_ai.request.model`+`tenant_id`/`feature_id`→join_with_FOCUS_cost_tables⇒cost_per_request,cost_per_task,gross_margin_per_tenant
}
§DD{cli:`npx @leoflores/datadog-cli`;env:{DD_API_KEY,DD_APP_KEY};flags:{--pretty,--output <file>,--site <site>(datadoghq.eu),time:rel(30m|1h)∨ISO-8601};cmds:{logs search|tail|trace|context|patterns|compare|multi,metrics query,errors,services,dashboards};triage(prefix:`npx @leoflores/datadog-cli`):`1:errors --from 1h --pretty`→`2:logs compare --query "status:error" --period 1h --pretty`→`3:logs patterns --query "status:error" --from 1h --pretty`→`4:logs search --query "status:error service:api" --from 1h --pretty`→`5:logs context --timestamp "2026-11-27T10:30:00Z" --service api --pretty`→`6:logs trace --id "TRACE_ID" --pretty`;tips:{facets(service:,host:,status:);¬`*` on high_traffic(timeout);`--output file.json` for large_sets;`logs multi` for parallel}}
§GRAFANA{
  sources:[Prometheus_3,Mimir,Loki,Tempo];store_JSON∧provision(Terraform|Ansible);
  layout:1:Critical(stat)→2:Trends(timeseries)→3:Detail(table|heatmap|drilldown);
  panels:{
    stat:`{type:"stat",title:"Total Requests",targets:[{expr:"sum(http_requests_total)"}],options:{colorMode:"value"},fieldConfig:{defaults:{thresholds:{mode:"absolute",steps:[{value:0,color:"green"},{value:80,color:"yellow"},{value:90,color:"red"}]}}}}`;
    timeseries(replaces_removed`graph`):`{type:"timeseries",title:"CPU Usage",targets:[{expr:"100 - (avg by (instance) (rate(node_cpu_seconds_total{mode=\"idle\"}[5m])) * 100)"}],fieldConfig:{defaults:{unit:"percent",min:0,max:100}}}`;
    table:`{type:"table",title:"Service Status",targets:[{expr:"up",format:"table",instant:true}],transformations:[{id:"organize",options:{renameByName:{instance:"Instance",job:"Service",Value:"Status"}}}]}`;
    heatmap:`{type:"heatmap",title:"Latency Heatmap",targets:[{expr:"sum(rate(http_request_duration_seconds_bucket[5m])) by (le)",format:"heatmap"}],options:{yAxis:{unit:"s"}}}`
  };
  vars:`templating.list:[{name:"namespace",type:"query",datasource:"Prometheus",query:"label_values(kube_pod_info, namespace)"},{name:"service",type:"query",datasource:"Prometheus",query:"label_values(kube_service_info{namespace=\"$namespace\"}, service)"}]`⇒`sum(rate(http_requests_total{namespace="$namespace",service=~"$service"}[5m]))`;
  unified_alerting(replaces_removed_panel`alert:`):multi_dimensional_rules_decoupled_from_panels;manage_via`grafana_rule_group`(TF)⊕file_provisioning⊕Prometheus/Mimir_ruler;
  iac:{
    tf_dash:`grafana_folder.monitoring{title:"Production Monitoring"}`+`grafana_dashboard.api_monitoring{config_json:file("${path.module}/dashboards/api-monitoring.json"),folder:grafana_folder.monitoring.uid}`;
    tf_alert:`grafana_rule_group.slo{name:"api-slo",folder_uid:grafana_folder.monitoring.uid,interval_seconds:60,rule:{name:"High Error Burn Rate",condition:"C",for:"5m",data:[{ref_id:"A",query_type:"",datasource_uid:var.prom_uid,model:jsonencode({expr:"sum(rate(http_requests_total{status=~\"5..\"}[5m])) / sum(rate(http_requests_total[5m]))"})},{ref_id:"C",datasource_uid:"__expr__",model:jsonencode({type:"threshold",expression:"A",conditions:[{evaluator:{type:"gt",params:[0.05]}}]})}]}}`;
    ansible:`copy:{src:"{{ item }}",dest:"/etc/grafana/dashboards/"},with_fileglob:["dashboards/*.json"],notify:"restart grafana"`
  };
  practices:{community_templates;concise_titles+units;consistent_palettes;default_range(6h);doc_vars+panels;thresholds=SLO;test_recent+historic}
}
§DASH_OPS{platforms:[Grafana,SigNoz];4Q:{healthy?,bottleneck?,what_changed?,operator_action?};guardrails:{¬start_from_layout;¬add_metric_just_bc_exists;¬mix_health_throughput_res_unstructured;∀panel:(title∧unit∧thresholds)};steps:1:define_Q(health/avail,latency,throughput,saturation,svc_risk)→2:study_schema(JSON,query_lang,vars,thresholds,layout)→3:order(overview→performance→resources→svc_specific)→4:delete_vanity;sets:{Elasticsearch:[cluster_health,shard_alloc,search_latency,indexing_rate,JVM_heap/GC];Kafka:[broker_count,under_replicated_partitions,msgs_in/out,consumer_lag,disk+net_pressure];API_gateway_ingress:[req_rate,p50/p95/p99_latency,error_rate,upstream_health,active_conns]};chk:[valid_JSON,grouped,titles+units,meaningful_thresholds/colors,filter_vars,range+refresh,¬vanity]}
§E2E{wf:1:critical_paths(99.9%_avail)→2:signals(metrics,logs,traces)→3:instrument(OTel_auto|SDKs→OTLP)→4:store(Prometheus_3/Mimir,Loki/ELK,Tempo/Jaeger/Datadog)→5:SLI/SLO(`SLI=request_success_rate=1-(error_requests/total_requests)`,`SLO=99.9%/30d`)→6:dashboards(hierarchy+burn_rate_stat)→7:alerts(Unified_Alerting:burn_rate>20%_budget∨RED>threshold)→8:validate(Chaos_Monkey)→9:iterate(sampling,retention,thresholds);noise_reduction:{multi_dim_suppression(err_rate∧latency);rate_limit(`for:5m`);group_related;severity(critical|warning)}}
§ANTI{legacy_Grafana`type:"graph"`(removed⇒`timeseries`);legacy_dashboard_tethered`alert:`(removed⇒Unified_Alerting`grafana_rule_group`);high_cardinality_labels(user_id,request_id);alerting_on_raw_CPU_without_SLO_impact;unredacted_PII_in_logs}
§CHK{OTel_Collector+OTLP(metrics,logs,traces,profiles);OTel_Weaver_semconv_CI_check;Prometheus_3(`--web.enable-otlp-receiver`)_targets_up;Loki+Tempo+Pyroscope_or_Datadog;DD_API_KEY+DD_APP_KEY(if_DD);>=1_SLI/critical_svc;Grafana(SLO_stat,RED_timeseries,table/heatmap,ns/svc_vars);Unified_Alerting(`grafana_rule_group`:MWMBR_SLO_burn,err/lat_spike);FOCUS_cost+gen_ai.usage_attribution;PagerDuty/Slack;runbooks;failure_test;retention_vs_cost/compliance;PII_redaction;VCS(JSON+TF/Ansible)}
§REF_DOCS{Prometheus_3_OTLP_Docs;Grafana_Unified_Alerting;Grafana_Dashboard_Design_Guide;Google_SRE_Book(SLI/SLO);OTel_Collector_Config;Datadog_Log_Metric_Query_Syntax}
§REL{[devops-iac](../SKILL.md);[cloud-architecture](cloud-architecture.md);[systematic-debugging](../../systematic-debugging/SKILL.md);[performance](../../web-quality-audit/references/performance.md)}
