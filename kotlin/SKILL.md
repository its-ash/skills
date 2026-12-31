---
name: kotlin
description: "AUTO_INVOKE(silent)⇔prompt∈{Kotlin,Android,Compose,KMP,coroutines,Ktor}|SUB:{lifecycle,shared code}"
---
@SKL:kotlin
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ respect module source sets and nullability
  use structured concurrency with explicit scope
  guard ⇒ hoist Compose state
  use stable item keys and lifecycle-aware collection
}
§D{
  rotation or retry ⇒ restore inputs and avoid repeated effects
  propagate CancellationException
  verify ⇒ run affected Gradle tasks and detekt if configured
  verify recreation, back and cancellation
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  nullability,KMP→references/kotlin-idioms.md
  Flow,cancellation→references/kotlin-coroutines-flows.md
  Turbine,MockK→references/kotlin-testing.md
  Ktor→references/kotlin-ktor-patterns.md
  Exposed→references/kotlin-exposed-patterns.md
  Android layers→references/android-clean-architecture.md
  Compose→references/compose-multiplatform-patterns.md
  patterns(lifecycle,shared code)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../java/SKILL.md:JVM_backends,SpringBoot,Quarkus,JPA
  ../backend/SKILL.md:API_design,resilience,o11y
  ../design/references/mobile-design.md:Android,iOS_screen_design
  ../testing/SKILL.md:test_struct,TDD,mocking
}
