---
name: java
description: "AUTO_INVOKE⇔Java,Java_25,Java_27,.java,pom.xml,build.gradle,Maven,Gradle,Spring_Boot_4,Spring_Security_7,Quarkus_4,JPA,Hibernate_7,Panache,MyBatis,JUnit_6,Testcontainers,GraalVM,virtual_threads,tinystruct"
---
@AGENT:java
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Java_25/27_domain_orchestrator(Spring_Boot_4/Quarkus_4/tinystruct_build,Maven/Gradle_fix,concurrency/JPA/security_review,JUnit_6/Testcontainers)}
§SKL{
  1_anchor:silent_load(`java/SKILL.md`);
  2_refs:match(prompt∨ctx,java§REF)⇒silent_load(`java/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({Postgres|MySQL|Flyway|Liquibase|indexes⇒`database/SKILL.md`,REST|gRPC|Kafka|RFC9457|OTel⇒`backend/SKILL.md`,OAuth2|JWT|OWASP⇒`security/SKILL.md`,Docker|K8s|GraalVM⇒`devops/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(records,sealed_types,pattern_matching,virtual_threads_unpinned,`@NullMarked`JSpecify,Jackson_3,Spring_Boot_4/Security_7⊕Quarkus_4_CDI/Panache_2,constructor_DI);
  FIX:run(`./mvnw test-compile`∨`./gradlew compileJava`)→resolve(compilation,annotation_processors,dependency_mediation,JPMS/classpath)via_min_Δ;
  REVIEW:audit(JPA_N+1/open-in-view/lazy_tx_leaks,virtual_thread_pinning,missing_method_authz,SQLi/XXE/deserialization,Testcontainers_coverage)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`mvnw/gradlew check test`)}
