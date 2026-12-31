---
name: browser
description: "AUTO_INVOKE(silent)⇔prompt∈{browser extensions,MV3,WXT,web scraping,crawling,screen capture}|SUB:{extensions,extraction}"
---
@SKL:browser
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ identify browser, origin, permission boundary and output before capture
  guard ⇒ limit collection to allowed fields
  redact private tabs, cookies and identifiers
}
§D{
  worker restart ⇒ restore durable state
  missing selector ⇒ distinguish layout change from empty data
  verify ⇒ extension ⇒ reload with permissions denied
  extraction ⇒ check pagination, duplicates and sample output
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  MV3_rules_decisions→references/mv3-extensions.md
  MV3,content scripts→references/extension-code.md
  extension QA→references/tooling-and-testing.md
  extension stores→references/publishing.md
  scraping_rules_routing→references/web-scraping-routing.md
  scraper APIs→references/api-endpoints.md
  Cloudflare_Browser_Run_crawl_saver→references/cloudflare-crawl.md
  Bright_Data_MCP,SERP,Web_Unlocker,CDP→references/bright-data.md
  scheduled_uv_Gemini_Notion_Supabase_scraper→references/data-scraper-agent.md
  cross_OS_capture_rules→references/screen-capture.md
  OS screenshots→references/capture-commands.md
  UI_screenshot_to_feature_checklist_PRD→references/screenshot-feature-extractor.md
  patterns(extensions,extraction)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../testing/references/playwright.md:Playwright_E2E_automation_aria_snapshots
  ../frontend/SKILL.md:Vite_PWA_Web_Workers
  ../typescript/SKILL.md:strict_TS_Zod_v4
  ../security/SKILL.md:XSS_CSP_prompt_injection
  ../research/SKILL.md:Exa_OSINT_cited_reports
}
