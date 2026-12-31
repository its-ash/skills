---
name: web-quality
description: "AUTO_INVOKE(silent)⇔prompt∈{Core Web Vitals,Lighthouse,WCAG,accessibility audit,web performance}|SUB:{measurement,accessibility}"
---
@SKL:web-quality
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ define target journey, device, build and network
  capture repeatable baseline
  guard ⇒ separate field percentiles from lab samples
  combine automated checks with manual keyboard and zoom
}
§D{
  slow interaction ⇒ trace input to paint before tuning
  focus loss ⇒ inspect DOM changes and restoration
  verify ⇒ repeat same scenario after fix
  report deltas, sample limits and remaining barriers by user impact
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  audit,launch→references/audit-checklist.md
  CWV,rendering→references/web-performance.md
  runtime performance→references/performance.md
  WCAG,ARIA→references/web-accessibility.md
  k6,load→references/benchmark.md
  realtime_p95/p99_latency,throughput,freshness→references/latency-critical-systems.md
  ship_readiness_score,blockers→references/production-audit.md
  post_deploy_URL_monitoring→references/canary-watch.md
  patterns(measurement,accessibility)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../seo/SKILL.md:deep_SEO_audit,schema_markup
  ../security/SKILL.md:CSP,headers,cookies_in_code
  ../security/references/web-vulnerability-testing.md:OWASP_pentest
  ../frontend/references/progressive-web-app.md:manifest,SW,offline
  ../design/references/ux-ui-optimizer.md:page_by_page_UX/UI_audit,APCA+WCAG_contrast_script,token_lint,visual_regression
  ../browser/references/screen-capture.md:capture_pages_for_report
}
