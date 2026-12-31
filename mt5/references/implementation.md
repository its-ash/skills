@REF:implementation
@PARENT:[mt5](../SKILL.md)
§SCOPE{optional patterns for trading software and reconciliation; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  tracks:classify(A:MQL5[.mq5,.mqh]|B:C++_DLL[#import+pack(8)]|C:Server_API[MT5APIServer.h]|D:LP_FIX_Bridge[Gateway_API]|E:Forex_CRM_QA[Cabinet,IB,PAMM,Deals]);
  mql5_mem:∀`new`⇒`CheckPointer(p)==POINTER_DYNAMIC`→`delete p;p=NULL`;handles(iMA/iRSI/iCustom)@`OnInit`+`IndicatorRelease`@`OnDeinit`¬OnTick;`ArrayResize(a,n,reserve)`+`ArraySize`¬`sizeof`;
  mql5_opt_mkt:incremental_`OnCalculate(prev_calculated)`;bound_`HistorySelect`;`OnTester`≥0.01;branch_netting/hedging;`OrderCalcMargin`+norm_lot(MIN/MAX/STEP)+stops_check;
  compile_scan:run(`python3 ../scripts/mt5_audit_cli.py scan <target>`);compile_owning_`.mq5`¬`.mqh`;ignore_exit_1⇒verify_UTF-16LE_`Result: 0 errors`+fresh_`.ex5`;
  dll_srv:x64+`struct pack(8)`+`offsetof()`+¬{string,dyn_arr,ptr};Server_API⇒x64_`/MT`,inspect_local_`MT5APIServer.h`(¬hallucinate_SDK),non-blocking_hooks→async_queue,clean_`Stop()`/`Release()`;
  bridge_fix:licensed_MT5_Gateway_API≠terminal_EA;LLM_strictly_outside_sync_order_path;`LP_qty=(MT_lots*MT_contract_size)/LP_unit`;first_class_`SENT_UNCERTAIN`→`RECONCILING`(¬blind_reroute);apply_fills∈`PENDING_CANCEL`;single_active_writer+fencing;4way_reconciliation;¬reset_FIX_seqnum_to_1;
  crm_qa:reconcile_`ENUM_DEAL_TYPE`_deals(¬orders);key≡`(server_id,login)`;`DEAL_TYPE_CREDIT`∉withdrawable_cash/RTS;MT_timeout⇒`UNKNOWN`+reconcile(¬blind_retry);RT_lot=open+close;PAMM_partial_withdraw⇒crystallize+scale_HWM;GMT+2/3_DST;100_USC=$1;
  crm_tests:Unit/Math(`../scripts/validate_ledger_invariants.py`)≻API_race/idempotency/BOLA≻Playwright_3_layer_asserts(UI+CRM_ledger+MT_deal,0_sleeps,API_seeded);
}
§D{
  MQL5_EA_indicator_script⇒load(`mql5-rules.md`)+run(`../scripts/mt5_audit_cli.py`)¬manual_guess;
  MT5_Server_API_plugin⇒load(`server-api-rules.md`)+read_local_`MT5APIServer.h`¬invent_callbacks;
  LP_FIX_bridge_routing⇒load(`lp-fix-bridge.md`+`bridge-architecture-and-ops.md`)¬terminal_OrderSend_copier;
  brokerage_CRM_IB_PAMM_QA⇒load(`forex-crm-qa.md`)+matching_{trader-funding-margin,ib-subib-commissions,copy-pamm-mam,rbac-sales-admin-security,mt4-mt5-reconciliation}¬generic_ecommerce_QA;
  disconnect_post_FIX_send⇒`SENT_UNCERTAIN`→`RECONCILING`¬backup_LP_resend;
}
