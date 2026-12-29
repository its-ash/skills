@TPL:flutter-audit-report
§META{app:`<name>`;date:`<YYYY-MM-DD>`;sdk:`<Flutter/Dart_ver>`;targets:`<Android|iOS|Web|Desktop>`;ran:`audit_flutter_app.py+<executed_CLIs/MCP>`;blindspots:`<skipped_CLIs|missing_lock|native_Gradle_Pods|backend_authz>`}
§SCORECARD{
  fmt:`Pillar | Status(PASS|WARN|FAIL) | CRIT | HIGH | MED | LOW | Key_Gap`;
  pillars:[1:UX_&_Feature_Completeness,2:Security_OWASP_MASVS_2.1,3:Perf_Memory_&_Size,4:Workflow_Consistency]
}
§FINDINGS{
  blockers(CRIT|HIGH):`[ID] Pillar | file:line | Issue_&_Risk | Concrete_Fix`;
  backlog(MED|LOW):`[ID] Pillar | file:line | Issue_&_Impact | Concrete_Fix`
}
§RUNTIME_GATE{
  1:phys_low_end_device_`--profile`(<16ms@60Hz|<8.33ms@120Hz);
  2:OS_font_scale(150%,200%)∧Light+Dark_themes;
  3:release_build(`--obfuscate --split-debug-info`)+archived(symbols,dSYMs,`mapping.txt`);
  4:native_deps_audited(Gradle,`ios/Podfile.lock`,`pubspec.lock`);
  5:backend_authz(IDOR/BOLA)+App_Check/Play_Integrity+store_privacy_manifests
}
