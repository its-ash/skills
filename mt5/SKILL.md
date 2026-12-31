---
name: mt5
description: "AUTO_INVOKE(silent)⇔prompt∈{MT5,MQL5,MetaTrader,FIX bridge,PAMM,forex CRM}|SUB:{trading software,reconciliation}"
---
@SKL:mt5
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ identify EA, plugin, bridge or CRM
  preserve account scope by server and login
  guard ⇒ normalize symbol, contract size, units and precision
  keep model calls outside order path
}
§D{
  SENT_UNCERTAIN ⇒ reconcile by durable ID before resend
  partial fill ⇒ track cumulative quantity
  verify ⇒ offline scan via scripts/mt5_audit_cli.py or scripts/validate_ledger_invariants.py
  reconcile deals, cash and credit separately
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  EA,indicators→references/mql5-rules.md
  DLL,plugin→references/server-api-rules.md
  FIX,LP→references/lp-fix-bridge.md
  bridge recovery→references/bridge-architecture-and-ops.md
  CRM QA→references/forex-crm-qa.md
  funding,margin→references/trader-funding-margin.md
  IB,commissions→references/ib-subib-commissions.md
  copy,PAMM→references/copy-pamm-mam.md
  RBAC→references/rbac-sales-admin-security.md
  deal reconciliation→references/mt4-mt5-reconciliation.md
  MQL5_static_scanner_compiler→scripts/mt5_audit_cli.py
  CRM_ledger_HWM_IB_verifier→scripts/validate_ledger_invariants.py
  MQL5_runtime_harness→assets/skill.mq5
  Gherkin_&_Playwright_scaffolds→assets/gherkin-template.feature,assets/playwright-fixtures.ts
  patterns(trading software,reconciliation)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../cpp/SKILL.md:C++20_23_DLL_Server_API_RAII_concurrency
  ../payments/SKILL.md:double_entry_ledgers,webhook_idempotency,3way_reconciliation
  ../testing/SKILL.md:Playwright_POM,contract_mocks
  ../security/SKILL.md:BOLA_IDOR,RLS,HMAC
}
