@REF:mql5-rules
§REL{../SKILL.md;server-api-rules.md;../scripts/mt5_audit_cli.py;../assets/skill.mq5;../../forex-crm-tester/references/mt4-mt5-reconciliation.md}
§WHEN{auditing|writing|profiling|compiling:`.mq5`,`.mqh`,EA,Indicator,Service,Script,hybrid_`#import "*.dll"`,Strategy_Tester,MQL5_Market}
§BUILD{
  cli:`metaeditor64.exe /compile:"<entry.mq5>" /inc:"<MQL5_dir>" /log:"<log>"`(`/s`=syntax_only);`mql.exe`/`mql64.exe`_removed@build_616;
  exit_code:returns_1_even_on_0_errors⇒ignore_rc;require(`Result: 0 errors`∧`.ex5`_mtime_advanced);
  encoding:Windows_stdout_silent+UTF-16LE_log(`\xff\xfe`|null_bytes)⇒decode_UTF-16LE(`/log:CON`_works@Wine);
  headers:¬compile_`.mqh`_directly(false_diagnostics)⇒compile_owning_`.mq5`;
  hot_reload:CLI_compile¬reload_charts⇒restart_`terminal64.exe`∨`#property service`(`CompileListenerService.mq5`→poll_`MQL5/Files/`→`ChartApplyTemplate`);
  os:{Linux/macOS:Wine(Docker|`/Applications/MetaTrader 5.app` bundled Wine);WSL:`[interop] enabled=true`+`wslpath -w`};
  ecosystem:{`PHUICMT/mcp-mt5`(MCP:compile/analyze_mql/tester.ini/HTML/.opt/logs);`NadirAliOfficial/mt5-cli`(`mt5c`,`mt5t`,`mt5d`);`ngSoftware/mql-clangd`(clangd+`.mqproj`_SIMD+hot-reload);`masdevid/mt5-quant`(89_MCP_tools);`junet03/mql5-codegraph`}
}
§PAT:MEMORY{
  MT5-MEM-01:`template<typename T> void SafeDelete(T *&p){ if(CheckPointer(p)==POINTER_DYNAMIC) delete p; p=NULL; }`;check_`!=POINTER_INVALID`_pre_deref;trace_early_returns+`CArrayObj`_ownership;verify_0_undeleted_objects@`OnDeinit`_log;
  MT5-MEM-02:init_handles_once@`OnInit`→check_`!=INVALID_HANDLE`→read@`CopyBuffer`→`SafeReleaseHandle`@`OnDeinit`(never_`iMA`/`iRSI`/`iATR`/`iMACD`/`iBands`/`iCustom`@`OnTick`/`OnCalculate`,prevents_64GB_genetic_opt_OOM);
  MT5-MEM-03:`ArrayResize(buf,1,reserve)`_then_grow(size=0_allocates_0_reserve;omitting_reserve_turns_0ms→228511ms);check_`==-1`;shrink+free_via_`ArrayResize(buf,n,-1)`|`ArrayFree(buf)`;newly_exposed_reserved_slots=undef;¬`ArrayResize`@`SetIndexBuffer`;
  MT5-MEM-04:`sizeof(dyn_arr)`=52B_wrapper(same_for_arr_params)⇒use_`ArraySize(a)`|`ArrayRange(a,dim)`;
  telemetry:`MQLInfoInteger(MQL_MEMORY_USED)`
}
§PAT:OPT{
  MT5-OPT-01:all_indicators_on_same_symbol_share_1_thread⇒`int start=(prev_calculated>0)?prev_calculated-1:0;`+throttle_`ChartRedraw()`;
  MT5-OPT-02:multi_symbol_EA⇒cache_per_sym(`prev_symbol`),copy_min_bars,gate_heavy_work_on_new_bar/timer,bound_`HistorySelect(from,to)`_tightly,inline_trivial_math_vs_layered_`iCustom`;
  MT5-OPT-03:`OnTester()`_returning_`0`/`0.0`_silently_drops_pass_from_opt_report⇒return_graded_floor(`0.01`);
  profiling:MetaEditor_sampling_profiler(`Debug -> Run profiling with hist. data`,~1000Hz);SIMD_`.mqproj`(`cpu_architecture`:`x64`/`avx`/`avx2`/`avx512`,note_CPU_compat_tradeoff)
}
§PAT:DLL{
  MT5-DLL-01:match_x64_DLL_to_`terminal64.exe`;MQL5_defaults_to_`pack(1)`⇒declare_`struct pack(8)`_matching_C++_`#pragma pack(push,8)`;order_fields_largest→smallest(double/long→int→short→char);assert_`offsetof()`_in_MQL5+`static_assert(offsetof(...))`_in_C++;forbid_{`string`,dynamic_arrays,classes,object_ptrs}@crossed_structs;prealloc_Unicode_`string &`_via_`StringInit(out,len)`_for_`wchar_t*`
}
§PAT:MARKET{
  MT5-MKT-01:{
    mode:branch_`AccountInfoInteger(ACCOUNT_MARGIN_MODE)`(`RETAIL_HEDGING`|`RETAIL_NETTING`|`EXCHANGE`);
    margin:`OrderCalcMargin(type,sym,vol,price,req)`≤`AccountInfoDouble(ACCOUNT_MARGIN_FREE)`(survives_$1.00_validation,prevents_`10019` `TRADE_RETCODE_NO_MONEY`);
    volume:clamp+step_normalize_via_`SYMBOL_VOLUME_MIN/MAX/STEP`(validation_tests_min_lot_`0.2`,never_hardcode_`0.01`);
    stops:validate_SL/TP/pending_vs_`SYMBOL_TRADE_STOPS_LEVEL`+`SYMBOL_TRADE_FREEZE_LEVEL`(prevents_`10016` `TRADE_RETCODE_INVALID_STOPS`);
    env:¬lock_to_hardcoded_symbol/timeframe(prevents_"There are no trading operations");Latin_chars_only_in_`Print`/`Comment`/logs
  }
}
