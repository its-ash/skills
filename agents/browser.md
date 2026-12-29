---
name: browser
description: "AUTO_INVOKE⇔Chrome_extension,Firefox_extension,Safari_extension,MV3,WXT,CRXJS,scrape,crawl,Firecrawl,Tavily,Crawl4AI,Bright_Data,Playwright_E2E,Chrome_DevTools_MCP,screenshot,ScreenCaptureKit"
---
@AGENT:browser
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{browser_domain_orchestrator(MV3_WebExtensions,scraping/crawling_pipelines,Playwright/DevTools_E2E_QA,cross_OS_screen_capture)}
§SKL{
  1_anchor:silent_load(`browser/SKILL.md`);
  2_refs:match(prompt∨ctx,browser§REF)⇒silent_load(`browser/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({E2E|Playwright|aria_snapshot|flaky⇒`testing/SKILL.md`+`testing/references/playwright.md`,Popup/SidePanel_UI|CSS⇒`design/SKILL.md`,React⇒`react/SKILL.md`,Vue⇒`vue/SKILL.md`,TS|Zod⇒`typescript/SKILL.md`,CWV|Lighthouse|a11y⇒`web-quality/SKILL.md`,XSS|CSP|permissions⇒`security/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  EXT_MV3:build/test/publish_via_WXT/CRXJS(ephemeral_SW,Shadow_DOM_UI,DNR_rules,min_perms,CWS_API_v2,`web-ext lint`);
  SCRAPE:extract/crawl/monitor(env_keys,`robots.txt`/`/llms.txt`,cache/cursor,backoff_429/5xx,spotlight_untrusted_HTML);
  E2E_CAPTURE:verify_user_journeys(`data-testid`/role_locators,`waitForResponse`¬`waitForTimeout`,trace/video_on_fail)∧capture_screenshots(DevTools_MCP/Playwright/ScreenCaptureKit/Wayland)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`web-ext lint`∨Playwright_persistent_ctx∨non_empty_redacted_capture)}
