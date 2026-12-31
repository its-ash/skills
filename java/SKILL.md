---
name: java
description: "AUTO_INVOKE(silent)⇔prompt∈{Java,JVM,Spring Boot,Quarkus,JPA,MyBatis,Maven}|SUB:{services,persistence}"
---
@SKL:java
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ read wrapper, Java release and framework
  keep validation at entry and transactions at service boundary
  guard ⇒ map domain errors to stable responses
  close resources and bound blocking work
}
§D{
  lazy relation ⇒ inspect query count and serialization outside transaction
  retry ⇒ guard side effects
  verify ⇒ run affected Maven or Gradle wrapper checks
  verify rollback, validation and query count on representative data
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  JDK,idioms→references/java-standards.md
  Spring Boot→references/springboot-patterns.md
  Spring auth→references/springboot-security.md
  MockMvc→references/springboot-testing.md
  Quarkus,CDI→references/quarkus-patterns.md
  Quarkus auth→references/quarkus-security.md
  QuarkusTest→references/quarkus-testing.md
  JPA,Hibernate→references/jpa-patterns.md
  MyBatis→references/mybatis-patterns.md
  tinystruct→references/tinystruct-patterns.md
  patterns(services,persistence)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/SKILL.md:API_design,resilience,o11y
  ../database/SKILL.md:schema,idx,migrations(JPA/MyBatis)
  ../kotlin/SKILL.md:Kotlin_JVM,Ktor,Android
  ../security/SKILL.md:auth,secrets,inj_review
  ../testing/SKILL.md:TDD,test_struct
  ../refactor/SKILL.md:nesting,magic_nums,method_size
}
