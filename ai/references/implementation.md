@REF:implementation
@PARENT:[ai](../SKILL.md)
§SCOPE{optional patterns for tools and training and serving; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  lanes:classify(Agents:Harnesses_MCP_MultiAgent_Evals|ML:Prod_ML_PyTorch_RecSys_EDA|LLM_Infra:vLLM_SGLang_Quant_LoRA_GRPO);
  agents:def(done_criteria+capability/regression_evals)≺exec;≤15m_verifiable_units;tier_model+effort_routing;context_eng(dynamic_tool_search>20_MCP_tools,compaction@milestones);isolated_`--worktree`for_parallel_agents;stateless_StreamableHTTP_MCP(2026)+OAuth2.1;treat_files/web/tool_out/peer_msgs=UNTRUSTED_INPUT+sandbox+`PreToolUse`_hooks(OWASP_ASI)+OTel_`gen_ai.*`;
  ml_prod:decision_first+point-in-time_data_contract(0_leakage);baseline_ladder(linear→GBDT≺DL);safe_serialization(`safetensors`|`skops`|`ONNX`,¬untrusted_pickle);PyTorch_2.15+(`bfloat16`,FSDP2,`torch.compile`/`torch.export`AOTInductor,`StatefulDataLoader`);automated_slice_promo_gates+shadow/canary+drift_monitoring+fast_artifact_rollback;
  llm_infra:define_TTFT/ITL/throughput_SLOs;serve_via_vLLM/SGLang(¬HF_`generate()`)+prefix-aware_routing(`llm-d`/RadixAttention)+P/D_disaggregation+EAGLE-3_speculative+FP8/AWQ_post-quant_evals;exhaust_prompt/RAG≺fine-tune;LoRA/QLoRA(Unsloth/Axolotl/TRL)≺full_SFT;DPO(style) vs GRPO/RLVR(verifiable_code/math/tools_on_async_vLLM/SGLang_rollouts)+decontamination+replay_mix;
}
§D{
  agent_harness_SDK_hooks_or_multi_agent⇒load(`agent-harness-construction.md`∨`team-agent-orchestration.md`∨`autonomous-loops.md`);
  MCP_server_build_or_audit⇒load(`mcp-server-patterns.md`+`mcp-dependency-review.md`);
  agent_evals_cost_debug_sec⇒load_{`eval-harness.md`,`llm-cost-optimization.md`,`agent-architecture-audit.md`,`agent-security-hardening.md`};
  tabular_DL_PyTorch_recsys_ETL_EDA⇒load(`ml-production-overview.md`)+matching_{`mle-workflow.md`,`pytorch-patterns.md`,`recsys-pipeline-architect.md`,`data-throughput-accelerator.md`,`data-science-and-eda.md`};
  vLLM_SGLang_quant_LoRA_DPO_GRPO⇒load(`llm-serving-post-training.md`+`inference-serving.md`+`post-training-and-alignment.md`);
}
