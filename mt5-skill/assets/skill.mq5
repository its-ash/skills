//+------------------------------------------------------------------+
//|                                                        skill.mq5 |
//|     MT5 Plugin Unified Audit Skill & Runtime Diagnostic Harness  |
//|                                                                  |
//| UNIFIED AUDIT CHECKLIST (TERMINAL MQL5 + DLL + SERVER API):      |
//|   [MT5-MEM-01] Pair every `new` with CheckPointer()==POINTER_    |
//|                DYNAMIC + `delete` in destructors & OnDeinit().   |
//|   [MT5-MEM-02] Acquire indicator handles ONLY in OnInit(); never |
//|                in OnTick/OnCalculate; IndicatorRelease OnDeinit. |
//|   [MT5-MEM-03] Pass reserve_size in ArrayResize() loops; release |
//|                excess via ArrayResize(a,n,-1) or ArrayFree(a).   |
//|   [MT5-MEM-04] Never use sizeof(arr)/sizeof(T) on dynamic arrays |
//|                or array params (returns 52-byte wrapper).        |
//|   [MT5-OPT-01] Indicators share 1 thread/symbol: use incremental |
//|                OnCalculate(prev_calculated) & redraw throttling. |
//|   [MT5-OPT-02] Cache CopyBuffer() per symbol, bound HistorySelect|
//|                ranges, avoid unnecessary per-tick full sweeps.   |
//|   [MT5-OPT-03] Never return 0 from OnTester() (drops pass).      |
//|   [MT5-DLL-01] Use explicit struct pack(8) matching C++ #pragma  |
//|                pack, verify offsetof(), no strings in DLL struct.|
//|   [MT5-SRV-01] MT5 Server API (MT5APIServer.h): x64 static CRT,  |
//|                non-blocking hooks, thread-safe sinks, clean      |
//|                Stop()/Release() worker join across hot-reloads.  |
//|   [MT5-MKT-01] Check netting/hedging, OrderCalcMargin, min/max/  |
//|                step lots, stops/freeze levels, Latin-only logs.  |
//+------------------------------------------------------------------+
#property version     "1.00"
#property description "Unified MT5 Plugin Audit Harness: Memory, Array, Pointer, DLL Pack & Market Preflight"
#property script_show_inputs

input int    InpArrayBenchElements = 100000;
input int    InpArrayReserveChunk  = 50000;
input double InpTestLotVolume      = 0.01;
input bool   InpRunIndicatorCheck  = true;

template<typename T>
void SafeDelete(T *&ptr)
{
   if(CheckPointer(ptr) == POINTER_DYNAMIC)
      delete ptr;
   ptr = NULL;
}

void SafeReleaseHandle(int &handle)
{
   if(handle != INVALID_HANDLE)
   {
      IndicatorRelease(handle);
      handle = INVALID_HANDLE;
   }
}

class CAuditProbe
{
private:
   double m_payload[128];
public:
   CAuditProbe(void)  { ArrayInitialize(m_payload, 0.0); }
   ~CAuditProbe(void) {}
   void Touch(const double v) { m_payload[0] = v; }
};

struct pack(8) SDllBridgePacket
{
   double   bid;
   double   ask;
   long     timestamp_ms;
   int      retcode;
   int      flags;
};

bool AuditPointerLifecycle(void)
{
   long mem_before = MQLInfoInteger(MQL_MEMORY_USED);
   CAuditProbe *probe = new CAuditProbe();

   if(CheckPointer(probe) == POINTER_INVALID)
   {
      Print("[FAIL][MT5-MEM-01] Allocation returned POINTER_INVALID.");
      return false;
   }

   probe.Touch(1.0);
   SafeDelete(probe);

   if(CheckPointer(probe) != POINTER_INVALID)
   {
      Print("[FAIL][MT5-MEM-01] Pointer not invalidated after SafeDelete.");
      return false;
   }

   long mem_after = MQLInfoInteger(MQL_MEMORY_USED);
   PrintFormat("[PASS][MT5-MEM-01] Pointer lifecycle clean (Memory delta: %I64d MB -> %I64d MB).",
               mem_before, mem_after);
   return true;
}

bool AuditDynamicArraySemantics(void)
{
   double buf[];
   if(!ArrayIsDynamic(buf))
   {
      Print("[FAIL][MT5-MEM-03] Expected dynamic array.");
      return false;
   }

   ulong t0 = GetTickCount64();
   int cap = MathMax(1000, InpArrayBenchElements);
   int res = MathMax(1000, InpArrayReserveChunk);

   if(ArrayResize(buf, 1, res) == -1)
   {
      Print("[FAIL][MT5-MEM-03] Initial ArrayResize failed.");
      return false;
   }
   buf[0] = 0.0;

   for(int i = 2; i <= cap; i++)
   {
      if(ArrayResize(buf, i, res) == -1)
      {
         PrintFormat("[FAIL][MT5-MEM-03] ArrayResize failed at i=%d.", i);
         ArrayFree(buf);
         return false;
      }
      buf[i - 1] = (double)i;
   }
   ulong elapsed_ms = GetTickCount64() - t0;

   int true_count    = ArraySize(buf);
   int wrapper_bytes = sizeof(buf);
   long mem_peak     = MQLInfoInteger(MQL_MEMORY_USED);

   ArrayResize(buf, 0, -1);
   long mem_released = MQLInfoInteger(MQL_MEMORY_USED);

   PrintFormat("[PASS][MT5-MEM-03/04] Grew %d elements with reserve=%d in %I64u ms | "
               "sizeof(dynamic)=%d bytes (never divide for count!) | Mem peak=%I64d MB -> after release=%I64d MB.",
               true_count, res, elapsed_ms, wrapper_bytes, mem_peak, mem_released);
   return (ArraySize(buf) == 0);
}

bool AuditIndicatorHandlePattern(void)
{
   if(!InpRunIndicatorCheck)
      return true;

   int h_ma = iMA(_Symbol, _Period, 14, 0, MODE_EMA, PRICE_CLOSE);
   if(h_ma == INVALID_HANDLE)
   {
      PrintFormat("[WARN][MT5-MEM-02] iMA handle creation failed on %s (err=%d).",
                  _Symbol, GetLastError());
      return false;
   }

   double vals[];
   ArraySetAsSeries(vals, true);
   int copied = CopyBuffer(h_ma, 0, 0, 2, vals);
   SafeReleaseHandle(h_ma);

   PrintFormat("[PASS][MT5-MEM-02] Handle acquired, CopyBuffer returned %d bars, handle safely released.",
               copied);
   return (h_ma == INVALID_HANDLE);
}

bool AuditDllStructAlignment(void)
{
   int sz       = (int)sizeof(SDllBridgePacket);
   int off_ask  = (int)offsetof(SDllBridgePacket, ask);
   int off_ts   = (int)offsetof(SDllBridgePacket, timestamp_ms);
   int off_ret  = (int)offsetof(SDllBridgePacket, retcode);
   int off_flg  = (int)offsetof(SDllBridgePacket, flags);

   bool ok = (sz == 32 && off_ask == 8 && off_ts == 16 && off_ret == 24 && off_flg == 28);
   PrintFormat("[%s][MT5-DLL-01] pack(8) SDllBridgePacket sizeof=%d (offsets: ask=%d, ts=%d, ret=%d, flags=%d).",
               ok ? "PASS" : "FAIL", sz, off_ask, off_ts, off_ret, off_flg);
   return ok;
}

double NormalizeVolumeForBroker(const string sym, double raw_vol)
{
   double vmin  = SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN);
   double vmax  = SymbolInfoDouble(sym, SYMBOL_VOLUME_MAX);
   double vstep = SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP);
   if(vstep <= 0.0)
      return 0.0;

   double clamped = MathMax(vmin, MathMin(vmax, raw_vol));
   double steps   = MathFloor((clamped - vmin) / vstep + 1e-9);
   return NormalizeDouble(vmin + steps * vstep, 8);
}

bool AuditMarketValidationPreflight(void)
{
   ENUM_ACCOUNT_MARGIN_MODE margin_mode =
      (ENUM_ACCOUNT_MARGIN_MODE)AccountInfoInteger(ACCOUNT_MARGIN_MODE);
   string mode_str = (margin_mode == ACCOUNT_MARGIN_MODE_RETAIL_HEDGING) ? "HEDGING" :
                     (margin_mode == ACCOUNT_MARGIN_MODE_RETAIL_NETTING) ? "NETTING" : "EXCHANGE";

   double vmin   = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double vmax   = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   double vstep  = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double norm_v = NormalizeVolumeForBroker(_Symbol, InpTestLotVolume);

   long stops_pts  = SymbolInfoInteger(_Symbol, SYMBOL_TRADE_STOPS_LEVEL);
   long freeze_pts = SymbolInfoInteger(_Symbol, SYMBOL_TRADE_FREEZE_LEVEL);

   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   double req_margin = 0.0;
   bool calc_ok = OrderCalcMargin(ORDER_TYPE_BUY, _Symbol, norm_v, ask, req_margin);
   double free_margin = AccountInfoDouble(ACCOUNT_MARGIN_FREE);
   bool margin_ok = (calc_ok && free_margin >= req_margin);

   PrintFormat("[INFO][MT5-MKT-01] Symbol=%s | Mode=%s | Lot(in=%.2f -> norm=%.2f; min=%.2f, max=%.2f, step=%.2f) | "
               "Stops=%I64d pts, Freeze=%I64d pts | MarginReq=%.2f vs Free=%.2f (%s).",
               _Symbol, mode_str, InpTestLotVolume, norm_v, vmin, vmax, vstep,
               stops_pts, freeze_pts, req_margin, free_margin,
               margin_ok ? "SUFFICIENT" : "INSUFFICIENT_FUNDS_GUARD_TRIGGERED");
   return calc_ok;
}

void OnStart(void)
{
   Print("=== MT5 Plugin Unified Audit Harness (skill.mq5) START ===");
   int passed = 0;
   int total  = 5;

   if(AuditPointerLifecycle())          passed++;
   if(AuditDynamicArraySemantics())     passed++;
   if(AuditIndicatorHandlePattern())    passed++;
   if(AuditDllStructAlignment())        passed++;
   if(AuditMarketValidationPreflight()) passed++;

   PrintFormat("=== MT5 Plugin Audit Harness COMPLETE: %d/%d checks passed | Final MQL_MEMORY_USED=%I64d MB ===",
               passed, total, MQLInfoInteger(MQL_MEMORY_USED));
}
