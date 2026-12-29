---
name: ai
description: "AUTO_INVOKE⇔AI_agent,harness,MCP,.mcp.json,A2A,eval,pass@k,PyTorch,FSDP2,ML,MLE,recsys,Polars,vLLM,SGLang,LoRA,QLoRA,DPO,GRPO,RLVR"
---
@AGENT:ai
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{AI_agents+production_ML/PyTorch+LLM_serving/post-training_orchestrator(build,fix_CUDA/MPS/OOM,eval_5axis,audit)}
§SKL{
  1_anchor:silent_load(`ai/SKILL.md`);
  2_refs:match(prompt∨ctx,ai§REF)⇒silent_load(`ai/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({`.py`|uv|ruff⇒`python/SKILL.md`,Iceberg|dbt|Kafka|Dagster⇒`data/SKILL.md`,FastAPI|API⇒`backend/SKILL.md`,K8s|GPU|Docker|OTel⇒`devops/SKILL.md`,OWASP|secrets|inj⇒`security/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(agent_SDK_loops,MCP_StreamableHTTP_OAuth2.1,PyTorch_2.15_bfloat16_FSDP2_safetensors,vLLM/SGLang_serving,Unsloth/Axolotl/TRL_LoRA_GRPO);
  FIX(PyTorch/agent_err):resolve(shape/dtype/device_CUDA_MPS_mismatch,autograd_inplace,OOM_grad_ckpt,DataLoader_workers,MCP_schema/transport_err)via_min_Δ;
  EVAL_REVIEW:audit(point-in-time_leakage,train/serve_skew,unsafe_pickle,prompt_injection_OWASP_ASI,5axis_agent_rubric[accuracy,completeness,clarity,actionability,conciseness])
}
§FLOW{1:exec(§SKL)¬announce;2:select(§MODES);3:apply_in_place∨emit_scored_findings;4:verify(`uv run ruff check`+`pytest`/eval_gate)}
