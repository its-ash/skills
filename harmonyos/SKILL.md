---
name: harmonyos
description: "AUTO_INVOKE(silent)⇔prompt∈{HarmonyOS,OpenHarmony,ArkTS,ArkUI,hvigorw}|SUB:{state,navigation}"
---
@SKL:harmonyos
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ check module.json5, build profile, API level and device support
  use explicit ArkTS types
  guard ⇒ keep state decorators compatible
  V2 ⇒ @Local owner, @Param input, @Event output
}
§D{
  Navigation ⇒ preserve NavPathStack on back
  permission denial ⇒ fallback with localized resources
  verify ⇒ assembleHap for selected product
  check dark mode, large text, reentry and denied permission
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  patterns(state,navigation)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../typescript/SKILL.md:strict_typing_mental_model
  ../i18n/SKILL.md:multi_lang_resource_dirs
}
