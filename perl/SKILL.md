---
name: perl
description: "AUTO_INVOKE(silent)⇔prompt∈{Perl,CPAN,Mojolicious,DBI,prove}|SUB:{modules,scripts}"
---
@SKL:perl
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ match declared Perl and dependency versions
  use strict, warnings and explicit context
  guard ⇒ three-argument open, checked I/O, bound SQL and list-form process arguments
}
§D{
  Unicode input ⇒ decode once and encode at boundary
  distinguish zero, empty and undef
  verify ⇒ syntax and affected prove cases in trusted project
  check malformed bytes, pipes and nonzero exits
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  syntax,modules→references/idioms.md
  taint,DBI→references/perl-security.md
  Test2,prove→references/perl-testing.md
  patterns(modules,scripts)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../security/SKILL.md:general_sec_checklists
  ../database/SKILL.md:DBI,DBIx::Class_schema_design
  ../debug/SKILL.md:failing_tests,runtime_errors_root_cause
}
