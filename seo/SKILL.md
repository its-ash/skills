---
name: seo
description: "AUTO_INVOKE(silent)⇔prompt∈{SEO,structured data,crawlability,GEO,CRO,copywriting,A/B testing}|SUB:{search,conversion}"
---
@SKL:seo
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ map search intent to canonical URL, rendered content and meaningful next action
  guard ⇒ align metadata, structured data and visible claims
  preserve accessible navigation and consent
}
§D{
  URL change ⇒ check redirects, canonical, sitemap and internal links
  experiment ⇒ define guardrail
  verify ⇒ inspect HTTP and rendered page, robots directives and primary conversion path
  separate measured changes from forecasts
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  robots_2MB_sitemap_IndexNow_CWV_hreflang→references/technical-seo.md
  on-page,schema→references/on-page-content.md
  SEO_audit_checklist,JSON-LD_schema_XSS_escape→references/audit-checklist.md,references/schema-markup.md
  GEO,AEO,programmatic SEO→references/generative-engine-optimization.md,references/programmatic-seo.md
  funnels,CRO,A/B→references/cro-overview.md,references/asset-frameworks.md,references/ab-testing.md
  copy,brand voice→references/content-writing-overview.md,references/copywriting.md,references/brand-voice.md
  blog,calendar,social→references/seo-blog-and-calendar.md,references/article-writing.md,references/social-content.md,references/social-publishing.md
  outreach,pitch,campaign→references/lead-intelligence.md,references/investor-materials.md,references/marketing-campaign.md
  patterns(search,conversion)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../web-quality/SKILL.md:Lighthouse_13_CWV_a11y_headers
  ../design/SKILL.md:landing_UI_hierarchy_UX_research
  ../product/SKILL.md:positioning_market_benchmarks
  ../i18n/SKILL.md:hreflang_multilingual_l10n
}
