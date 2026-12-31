---
name: product
description: "AUTO_INVOKE(silent)⇔prompt∈{product strategy,PRD,MVP,PMF,prioritization,market research}|SUB:{requirements,discovery}"
---
@SKL:product
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ tie user problem and evidence to a measurable outcome
  label assumptions
  guard ⇒ define smallest useful release, exclusions, dependencies and observable acceptance criteria
}
§D{
  weak evidence ⇒ choose cheapest falsifiable experiment
  metric gain ⇒ check harms by segment
  verify ⇒ map requirements to flows and failure states
  specify baseline, event, denominator and decision threshold
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  PMF,pricing,strategy→references/product-diagnostics.md
  PRD to SDD,AI_evals_PRD→references/product-capability.md
  TAM,SAM,SOM→references/market-research.md
  competitor analysis→references/competitive-platform-analysis.md
  benchmark design→references/benchmark-methodology.md
  comparison report→references/competitive-report-structure.md
  brandbook,Dunford_positioning→references/brand-discovery.md
  PRD,requirements→references/requirements-and-ba.md
  patterns(requirements,discovery)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../architect/SKILL.md:ADRs,arch_post_capability_plan
  ../ai/SKILL.md:AI_eval_harness,agent_guardrails,LLM_cost
  ../design/references/ux-research-overview.md:personas,journeys,real_user_usability_tests
  ../design/SKILL.md:visual_polish_assessment
  ../seo/SKILL.md:GEO_AI_search_citation_visibility
  ../web-quality/SKILL.md:post_launch_canary_watch
  ../seo/references/cro-overview.md:CRO_landing_pricing_signup_onboarding
  ../seo/references/content-writing-overview.md:launch_campaigns,brand_voice,investor_materials
  ../research/SKILL.md:cited_multi_source_market_data
}
