---
name: game-design
description: "AUTO_INVOKE(silent)⇔prompt∈{game design,GDD,game economy,level design,playtest}|SUB:{mechanics,balance}"
---
@SKL:game-design
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ define player verb, feedback, win and loss
  teach first action in safe play
  guard ⇒ expose rules and odds
  support remapping, readable cues and motion options
}
§D{
  disconnect ⇒ restore checkpoint without duplicate rewards
  balance ⇒ model sources, sinks and caps
  verify ⇒ play first session and retry
  compare completion time, failure locations and resource growth across skill levels
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  patterns(mechanics,balance)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../design/SKILL.md:HUD_UI_flows_onboarding
  ../design/references/ux-research-overview.md:playtest_protocols_usability_metrics
  ../product/SKILL.md:retention_KPIs_monetization_strategy
}
