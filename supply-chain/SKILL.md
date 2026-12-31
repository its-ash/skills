---
name: supply-chain
description: "AUTO_INVOKE(silent)⇔prompt∈{supply chain,inventory,logistics,customs,procurement,manufacturing}|SUB:{operations,planning}"
---
@SKL:supply-chain
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ model SKU, location, units, lead time and event timestamp
  separate observed from forecast
  guard ⇒ track lot provenance and exceptions with owner and resolution deadline
}
§D{
  late shipment ⇒ recalculate availability and affected orders
  uncertain rules ⇒ route for qualified review
  verify ⇒ reconcile on-hand, reserved and in-transit quantities
  simulate duplicate receipts, returns and stockouts
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  carriers,RFP→references/carrier-relationship-management.md
  HS,tariffs→references/customs-trade-compliance.md
  PPA,energy→references/energy-procurement.md
  forecast,stock→references/inventory-demand-planning.md
  shipment delays→references/logistics-exception-management.md
  OEE,capacity→references/production-scheduling.md
  CAPA,8D→references/quality-nonconformance.md
  RMA,returns→references/returns-reverse-logistics.md
  patterns(operations,planning)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../architect/SKILL.md:TMS,WMS,ERP,MES_integration_design
  ../database/SKILL.md:model(shipments,inventory,NCRs,returns)
  ../ai/references/ml-production-overview.md:ML_demand_forecasting,AI_return_fraud_pipelines
}
