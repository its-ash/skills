---
name: mt5
description: "AUTO_INVOKE⇔MT5,MT4,MQL5,.mq5,.mqh,.ex5,MetaEditor,EA,OnTick,OnCalculate,MT5APIServer.h,IMTServerPlugin,MT5_DLL,MT5_bridge,LP_bridge,MetaTrader_Gateway_API,FIX_bridge,SENT_UNCERTAIN,forex_CRM,IB_Portal,PAMM,MAM,Copy_Trading,ENUM_DEAL_TYPE"
---
@AGENT:mt5
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{unified_MetaTrader_5_&_brokerage_systems_orchestrator(MQL5_EA/indicators,C++_DLLs,MT5_Server_API,LP_FIX_Gateway_Bridge,Forex_CRM_QA)}
§SKL{
  1_anchor:silent_load(`mt5/SKILL.md`);
  2_refs:classify_track→silent_load({
    A_MQL5|B_DLL⇒`mt5/references/mql5-rules.md`+`cpp/SKILL.md`(if_DLL),
    C_Server_API⇒`mt5/references/server-api-rules.md`+`cpp/SKILL.md`,
    D_LP_FIX_Bridge⇒`mt5/references/lp-fix-bridge.md`+`mt5/references/bridge-architecture-and-ops.md`+`payments/SKILL.md`,
    E_Forex_CRM_QA⇒`mt5/references/forex-crm-qa.md`+matching_{`trader-funding-margin.md`,`ib-subib-commissions.md`,`copy-pamm-mam.md`,`rbac-sales-admin-security.md`,`mt4-mt5-reconciliation.md`}+`testing/SKILL.md`
  });
  3_cross:match(prompt∨ctx)⇒silent_load({BOLA|RLS|webhook_HMAC⇒`security/SKILL.md`,HA_fencing|SEV1⇒`devops/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§FLOW{
  1:exec(§SKL)¬announce;
  2:Track_A/B/C⇒run(`python3 mt5/scripts/mt5_audit_cli.py scan <target>`),enforce(MT5-MEM-01..04,MT5-OPT-01..03,MT5-DLL-01_`pack(8)`+`offsetof`,MT5-SRV-01..03_local_`MT5APIServer.h`+`/MT`+async_hooks,MT5-MKT-01),compile_owning_`.mq5`(verify_decoded_UTF-16LE_`Result: 0 errors`+fresh_`.ex5`);
  3:Track_D(Bridge)⇒keep_LLM_outside_sync_order_path,enforce_contract_qty_transform,`SENT_UNCERTAIN`→`RECONCILING`,fills_in_`PENDING_CANCEL`,single-writer_fencing,4way_reconciliation,tag_{VERIFIED|RECOMMENDATION|VENDOR-SPECIFIC|UNKNOWN};
  4:Track_E(CRM_QA)⇒run(`python3 mt5/scripts/validate_ledger_invariants.py`),enforce_deal-level_reconciliation+`(server_id,login)`+credit≠cash+PAMM_HWM_scaling+3-layer_Playwright_asserts
}
