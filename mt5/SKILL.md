---
name: mt5
description: "AUTO_INVOKE(silent)⇔prompt∈{MT5,MT4,MQL5,.mq5,.mqh,.ex5,MetaEditor,EA,OnTick,OnCalculate,OnTester,CopyBuffer,ArrayResize,CheckPointer,IndicatorRelease,MT5APIServer.h,IMTServerPlugin,MT5_DLL,struct_pack,MT5_bridge,LP_bridge,MetaTrader_Gateway_API,FIX_bridge,ExecutionReport,SENT_UNCERTAIN,A-book,B-book,drop_copy,forex_CRM,Client_Cabinet,IB_Portal,PAMM,MAM,Copy_Trading,HWM,DEAL_TYPE_CREDIT,ENUM_DEAL_TYPE}|SUB:{mql5-rules,server-api-rules,lp-fix-bridge,bridge-architecture-and-ops,forex-crm-qa,trader-funding-margin,ib-subib-commissions,copy-pamm-mam,rbac-sales-admin-security,mt4-mt5-reconciliation}"
---
@SKL:mt5
§R{
  tracks:classify(A:MQL5[.mq5,.mqh]|B:C++_DLL[#import+pack(8)]|C:Server_API[MT5APIServer.h]|D:LP_FIX_Bridge[Gateway_API]|E:Forex_CRM_QA[Cabinet,IB,PAMM,Deals]);
  mql5_mem:∀`new`⇒`CheckPointer(p)==POINTER_DYNAMIC`→`delete p;p=NULL`;handles(iMA/iRSI/iCustom)@`OnInit`+`IndicatorRelease`@`OnDeinit`¬OnTick;`ArrayResize(a,n,reserve)`+`ArraySize`¬`sizeof`;
  mql5_opt_mkt:incremental_`OnCalculate(prev_calculated)`;bound_`HistorySelect`;`OnTester`≥0.01;branch_netting/hedging;`OrderCalcMargin`+norm_lot(MIN/MAX/STEP)+stops_check;
  compile_scan:run(`python3 scripts/mt5_audit_cli.py scan <target>`);compile_owning_`.mq5`¬`.mqh`;ignore_exit_1⇒verify_UTF-16LE_`Result: 0 errors`+fresh_`.ex5`;
  dll_srv:x64+`struct pack(8)`+`offsetof()`+¬{string,dyn_arr,ptr};Server_API⇒x64_`/MT`,inspect_local_`MT5APIServer.h`(¬hallucinate_SDK),non-blocking_hooks→async_queue,clean_`Stop()`/`Release()`;
  bridge_fix:licensed_MT5_Gateway_API≠terminal_EA;LLM_strictly_outside_sync_order_path;`LP_qty=(MT_lots*MT_contract_size)/LP_unit`;first_class_`SENT_UNCERTAIN`→`RECONCILING`(¬blind_reroute);apply_fills∈`PENDING_CANCEL`;single_active_writer+fencing;4way_reconciliation;¬reset_FIX_seqnum_to_1;
  crm_qa:reconcile_`ENUM_DEAL_TYPE`_deals(¬orders);key≡`(server_id,login)`;`DEAL_TYPE_CREDIT`∉withdrawable_cash/RTS;MT_timeout⇒`UNKNOWN`+reconcile(¬blind_retry);RT_lot=open+close;PAMM_partial_withdraw⇒crystallize+scale_HWM;GMT+2/3_DST;100_USC=$1;
  crm_tests:Unit/Math(`scripts/validate_ledger_invariants.py`)≻API_race/idempotency/BOLA≻Playwright_3_layer_asserts(UI+CRM_ledger+MT_deal,0_sleeps,API_seeded);
}
§D{
  MQL5_EA_indicator_script⇒load(`references/mql5-rules.md`)+run(`scripts/mt5_audit_cli.py`)¬manual_guess;
  MT5_Server_API_plugin⇒load(`references/server-api-rules.md`)+read_local_`MT5APIServer.h`¬invent_callbacks;
  LP_FIX_bridge_routing⇒load(`references/lp-fix-bridge.md`+`references/bridge-architecture-and-ops.md`)¬terminal_OrderSend_copier;
  brokerage_CRM_IB_PAMM_QA⇒load(`references/forex-crm-qa.md`)+matching_{trader-funding-margin,ib-subib-commissions,copy-pamm-mam,rbac-sales-admin-security,mt4-mt5-reconciliation}¬generic_ecommerce_QA;
  disconnect_post_FIX_send⇒`SENT_UNCERTAIN`→`RECONCILING`¬backup_LP_resend;
}
§REF{
  MQL5_mem,pointers,ArrayResize,CopyBuffer,OnCalculate,OnTester,DLL_pack8,Market,compile→references/mql5-rules.md;
  MT5APIServer,IMTServerPlugin,hooks,sinks,hot_reload,static_CRT→references/server-api-rules.md;
  LP_FIX_bridge_invariants,epistemic_labels,idempotency,risk_routing→references/lp-fix-bridge.md;
  bridge_pipeline,FIX_FSM,crash_tests,SEV_runbooks,telemetry→references/bridge-architecture-and-ops.md;
  brokerage_CRM_QA_protocol,test_pyramid,invariants→references/forex-crm-qa.md;
  KYC,PSP_idempotency,withdraw_race,RTS,USC,margin,credit,NBP→references/trader-funding-margin.md;
  IB/Sub_IB_tiers,caps,RT_lots,attribution,clawback→references/ib-subib-commissions.md;
  Copy/MAM/PAMM,min_lot_10014,Hedging_vs_Netting,HWM_redemption→references/copy-pamm-mam.md;
  Sales/Retention_IDOR,VoIP_mask,Maker_Checker,CySEC_30to1,impersonation→references/rbac-sales-admin-security.md;
  MT4_vs_MT5_deals,VWAP,18_ENUM_DEAL_TYPE,UNKNOWN_timeout,GMT+2_DST→references/mt4-mt5-reconciliation.md;
  MQL5_static_scanner_compiler→scripts/mt5_audit_cli.py;
  CRM_ledger_HWM_IB_verifier→scripts/validate_ledger_invariants.py;
  MQL5_runtime_harness→assets/skill.mq5;
  Gherkin_&_Playwright_scaffolds→assets/gherkin-template.feature,assets/playwright-fixtures.ts;
}
§REL{
  ../cpp/SKILL.md:C++20_23_DLL_Server_API_RAII_concurrency;
  ../payments/SKILL.md:double_entry_ledgers,webhook_idempotency,3way_reconciliation;
  ../testing/SKILL.md:Playwright_POM,contract_mocks;
  ../security/SKILL.md:BOLA_IDOR,RLS,HMAC;
}
