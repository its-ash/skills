---
name: cpp
description: "AUTO_INVOKE(silent)⇔prompt∈{C++,CMake,CTest,RAII,clang-tidy,sanitizers}|SUB:{ownership,build}"
---
@SKL:cpp
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ read target standard, compiler flags and ABI before changing interfaces
  guard ⇒ RAII owners
  borrowed views must outlive use
  keep exceptions inside ABI boundary
}
§D{
  async capture ⇒ check lifetime through cancellation
  shared state ⇒ lock order and shutdown
  verify ⇒ build affected preset and run CTest
  lifetime or race risk ⇒ supported sanitizer in separate build
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  RAII,ownership→references/core-guidelines.md
  CTest,fuzz,sanitizers→references/cpp-testing.md
  CMake,vcpkg,modules→references/modern-cpp-tooling.md
  patterns(ownership,build)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../debug/SKILL.md:root_cause(crashes,segfaults,mem_bugs)
  ../dotnet/references/windows-desktop-e2e.md:E2E_tests(Win32,MFC,Qt)
  ../security/SKILL.md:in_val,secure_defaults
}
