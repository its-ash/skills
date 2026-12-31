@REF:implementation
@PARENT:[seo](../SKILL.md)
§SCOPE{optional patterns for search and conversion; match project versions and constraints; parent rules win; no implicit upgrades or external actions}
§R{
  lanes:classify(SEO_GEO:Crawl_Tech_Schema_AI_Citations|CRO_Exp:Funnels_Forms_Pricing_AB_Testing|Content:Copywriting_Articles_Social_Outreach_Decks);
  tech_seo:crawl/index→CWV(LCP≤2.5s,INP≤200ms,CLS≤0.1)&HTML≤2MB→on-page(1_intent/page,title_50-60c,meta_150-160c,1×H1,self-canonical)→JSON-LD_matching_visible(escape_`<`→`\u003c`)→GEO(separate_AI_training_bots≠search_bots:`OAI-SearchBot`,`PerplexityBot`,`/llms.txt`,direct_cited_answers)+IndexNow;¬scaled_content_abuse;
  cro_exp:show_value≺ask_CTA;progressive_profiling(min_fields,on-blur_inline_val,guest_checkout+express_wallets,Passkeys/SSO_first);post-aha_paywalls+click-to-cancel_parity(0_dark_patterns,WCAG_2.2_AA,44px_touch);Edge/SSR_A/B_flags+SRM_gate(χ²_p<0.001)+CUPED+mSPRT/FDR;
  content_growth:research+load_`VOICE_PROFILE`≺draft→SEO/GEO_pass→strip_AI_slop;cite_every_stat/quote(0_fabrication)+first-hand_E-E-A-T_info_gain;platform-native_repurposing+1_earned_CTA;human_approval≺outbound_publish/send(verify_SPF/DKIM/DMARC,X_API_v2);
}
§D{
  SEO_or_GEO_audit_schema_pSEO⇒load_{`audit-checklist.md`,`technical-seo.md`,`on-page-content.md`,`schema-markup.md`,`generative-engine-optimization.md`,`programmatic-seo.md`};
  landing_pricing_checkout_onboarding_paywall_CRO_or_AB_test⇒load(`cro-overview.md`+`asset-frameworks.md`+`ab-testing.md`);
  page_copy_blogs_social_outreach_pitch_campaign⇒load(`content-writing-overview.md`)+matching_{`copywriting.md`,`seo-blog-and-calendar.md`,`brand-voice.md`,`article-writing.md`,`social-content.md`,`social-publishing.md`,`lead-intelligence.md`,`investor-materials.md`,`marketing-campaign.md`};
}
