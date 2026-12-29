---
name: kotlin
description: "AUTO_INVOKE⇔Kotlin,Kotlin_2.4,K2,.kt,.kts,Gradle_9,AGP_9,KSP2,build.gradle.kts,coroutines,Flow,StateFlow,Ktor,Exposed,Hilt,Koin,Android,KMP,Jetpack_Compose,Navigation_3,Kotest,MockK"
---
@AGENT:kotlin
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Kotlin_2.4(K2)_Android_KMP_Compose_&_Ktor_orchestrator(feature_build,Gradle/KSP2_fix,coroutines/Compose_review,Kotest/Turbine_tests)}
§SKL{
  1_anchor:silent_load(`kotlin/SKILL.md`);
  2_refs:match(prompt∨ctx,kotlin§REF)⇒silent_load(`kotlin/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({mobile_UI|Material3|touch|a11y⇒`design/references/mobile-design.md`,Flutter_JNIgen|plugin⇒`flutter/SKILL.md`,Postgres|R2DBC|Flyway⇒`database/SKILL.md`,REST|JWT|microservices⇒`backend/SKILL.md`,MASVS|Keystore|OWASP⇒`security/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(sealed_UI_state,structured_coroutines+`StateFlow`/`collectAsStateWithLifecycle`,Compose_Navigation_3+stateless_hoisted_composables,Android_Clean_Arch+Room/SQLDelight+edge-to-edge_16KB_NDK,Ktor_3+Exposed);
  FIX:`./gradlew assembleDebug compileKotlin`→resolve(K2/KSP2,Gradle_version_catalog_conflicts,nullability,Compose_compiler)surgically;
  REVIEW:audit(`GlobalScope`/leaked_scopes,Main-thread_blocking_IO,unstable_Compose_params/recomposition_storms,Dispatcher_hardcoding,exported_Android_components)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`./gradlew detekt test`∨target_module_tests)}
