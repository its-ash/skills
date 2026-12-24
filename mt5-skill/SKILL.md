---
name: mt5-skill
description: "AUTO_INVOKE(silent)⇔prompt∈{MT5_plugin,MQL5,.mq5,.mqh,.ex5,MetaEditor,metaeditor64,Expert_Advisor,EA,OnTick,OnCalculate,OnTester,CopyBuffer,ArrayResize,CheckPointer,IndicatorRelease,SetIndexBuffer,Strategy_Tester,MQL5_Market,MT5APIServer.h,IMTServerPlugin,IMTServerAPI,MT5_DLL,struct_pack,MT5_memory_leak,MT5_audit}∧¬{MT4_only_legacy,forex_CRM_only}|SUB:{mql5-rules,server-api-rules}"
---
@SKL:mt5-skill
§R{
  tracks:classify(A:MQL5_terminal[.mq5,.mqh]|B:hybrid_DLL[#import"*.dll"+.cpp]|C:Server_API[MT5APIServer.h,IMTServerPlugin])→route;
  scan_first:`python3 scripts/mt5_audit_cli.py scan <target>`∧MCP(`mcp-mt5`|`mt5-quant`)?use;
  compile:`metaeditor64.exe /compile:<.mq5> /inc:<MQL5> /log:<log>`(/s=syntax);¬compile_standalone_.mqh;ignore_exit_1⇒verify(`Result: 0 errors`@UTF-16LE_log∧fresh_.ex5_mtime);
  no_hot_reload:CLI_compile¬reload_charts⇒restart_`terminal64.exe`∨`#property service`(`CompileListenerService.mq5`→`ChartApplyTemplate`);
  MT5-MEM-01:∀`new`⇒guaranteed_`delete`@all_exits/dtor/`OnDeinit`;guard(`CheckPointer(p)==POINTER_DYNAMIC`→`delete p;p=NULL`,`!=POINTER_INVALID`→deref);0_undeleted_objects;
  MT5-MEM-02:iMA/iRSI/iATR/iMACD/iBands/iCustom⇒ONLY@`OnInit`(`!=INVALID_HANDLE`),reuse@`CopyBuffer`,free@`IndicatorRelease`@`OnDeinit`¬OnTick/OnCalculate;
  MT5-MEM-03:`ArrayResize(a,n,reserve)`@loops(size≥1_for_alloc);check(`==-1`);free_excess(`ArrayResize(a,n,-1)`|`ArrayFree`);¬`ArrayResize`@`SetIndexBuffer`;
  MT5-MEM-04:¬`sizeof(arr)/sizeof(T)`@dynamic_arr/params(52B_wrapper)⇒`ArraySize`|`ArrayRange`;
  MT5-OPT-01..03:indicators_share_1_thread/sym⇒incremental_`OnCalculate(prev_calculated)`+throttle_`ChartRedraw`;cache_`CopyBuffer`/`prev_symbol`;bound_`HistorySelect(from,to)`;`OnTester`¬return_0⇒floor(0.01);
  MT5-DLL-01:x64_parity;`struct pack(8)`≡C++`#pragma pack(push,8)`;order_largest→smallest;assert_`offsetof()`;¬{string,dyn_arr,class,ptr}@DLL_struct;prealloc_`string&`(`StringInit`);
  MT5-SRV-01..03:x64_DLL+static_CRT(`/MT`);inspect_local_`MT5APIServer.h`(¬guess_sigs);non-blocking_hooks→async_worker_queue;sync_shared_state;full_lifecycle(`MTServerAbout`→`MTServerCreate`→`Start`→`IMTConPluginSink`→`Stop`[unsub,join,persist]→`Release`);throttle_`*Request`;handle_`MT_RET_ERR_NOTIMPLEMENT`;
  MT5-MKT-01:branch_`ACCOUNT_MARGIN_MODE`(netting/hedging);`OrderCalcMargin`≤`ACCOUNT_MARGIN_FREE`(10019);norm_lot(`SYMBOL_VOLUME_MIN/MAX/STEP`);check_`STOPS_LEVEL`/`FREEZE_LEVEL`(10016);¬hardcode_sym/TF;Latin_logs_only;
  runtime_harness:deploy_`assets/skill.mq5`→`<MT5_Data>/MQL5/Scripts/`→compile→check_`MQL5/Logs/YYYYMMDD.log`(`MQL_MEMORY_USED`,offsets,preflight);
  out:severity_ordered(Severity|Rule_ID|File:Line|Root_Cause|Patch)+minimal_diffs+verify_cmd;¬claim_pass_wo_decoded_log
}
§D{
  compiling_.mqh⇒compile_owning_.mq5¬standalone_.mqh;
  metaeditor_exit_1⇒parse_UTF-16LE_log+ex5_mtime¬trust_exit_code;
  new_alloc⇒`CheckPointer(p)==POINTER_DYNAMIC`+`delete p;p=NULL`¬raw_delete;
  indicator_in_OnTick⇒move_handle_to_OnInit+CopyBuffer¬recreate_per_tick;
  ArrayResize_in_loop⇒pass_reserve_size+release_-1¬2arg_ArrayResize;
  dynamic_arr_len⇒`ArraySize`/`ArrayRange`¬`sizeof(a)/sizeof(T)`;
  OnTester_reject⇒return_0.01¬return_0.0;
  DLL_struct⇒`struct pack(8)`+`offsetof()`¬default_pack1_or_string_member;
  server_hook_IO⇒offload_async_queue¬block_server_thread;
  server_SDK_sig⇒read_local_`MT5APIServer.h`¬guess_from_memory;
  market_lot⇒normalize(MIN/MAX/STEP)+OrderCalcMargin¬hardcode_0.01
}
§REF{
  mql5,memory,pointer,ArrayResize,CopyBuffer,OnCalculate,OnTester,DLL,pack,Market,compile,Wine,WSL→references/mql5-rules.md;
  MT5APIServer,IMTServerPlugin,IMTServerAPI,hook,sink,hot-reload,CRT,Request→references/server-api-rules.md;
  static_scan,compile_wrapper→scripts/mt5_audit_cli.py;
  runtime_self_check,MQL_MEMORY_USED→assets/skill.mq5
}
§REL{
  ../mt5-bridge/SKILL.md:institutional_MT5_LP_FIX_bridge_routing_reconciliation;
  ../forex-crm-tester/SKILL.md:brokerage_CRM_MT4_MT5_reconciliation_retcodes;
  ../cpp/SKILL.md:C++20_23_RAII_concurrency_sanitizers
}
