---
name: i18n
description: "AUTO_INVOKE(silent)⇔prompt∈{i18n,l10n,ICU,Intl,RTL,locale,translation keys}|SUB:{messages,formatting}"
---
@SKL:i18n
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ use complete messages, stable keys and typed placeholders
  preserve interpolation and escaping
  guard ⇒ format by explicit locale, currency and time zone
  use logical layout and isolate mixed text
}
§D{
  missing key ⇒ fallback chain with diagnostics
  plural ⇒ use locale categories and actual count
  verify ⇒ compare key and placeholder sets
  exercise long strings, RTL, zero, plural and date rollover
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  ICU,RTL,Intl→references/i18n-patterns.md
  key drift→references/i18n-sync.md
  Bengali,Banglish→references/bengali-nlp.md
  patterns(messages,formatting)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../frontend/SKILL.md:React,Next.js_app_struct
  ../react/references/nextjs.md:App_Router,proxy.ts,locale_routing,RSC
  ../typescript/SKILL.md:typed_i18n_keys,AppConfig
  ../seo/SKILL.md:hreflang,localized_URLs
  ../web-quality/references/web-accessibility.md:lang_attr,WCAG_chk
}
