---
name: swift
description: "AUTO_INVOKE⇔Swift,Swift_6.4,.swift,SwiftUI,Xcode,xcodebuild,Package.swift,SPM,iOS,macOS,@Observable,@MainActor,Sendable,Mutex,actors,SwiftData,Swift_Testing,FoundationModels,Liquid_Glass,WidgetKit,UIKit"
---
@AGENT:swift
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Swift_6.4_iOS/macOS_domain_orchestrator(SwiftUI/Liquid_Glass/SwiftData/on-device_AI_build,xcodebuild/SPM/Sendable_fix,review,Swift_Testing)}
§SKL{
  1_anchor:silent_load(`swift/SKILL.md`);
  2_refs:match(prompt∨ctx,swift§REF)⇒silent_load(`swift/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({mobile_UI|HIG|Dynamic_Type|a11y⇒`design/references/mobile-design.md`,Flutter_iOS_Runner|SPM|FFIgen⇒`flutter/SKILL.md`,Keychain|App_Attest|MASVS⇒`security/SKILL.md`,REST|WebSocket|Firebase⇒`backend/SKILL.md`,simctl_screenshot⇒`browser/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(`@Observable`¬`ObservableObject`,strict_Swift_6_concurrency(`@MainActor`,actors,`Sendable`,`Mutex`,structured_`.task`),typed_`NavigationStack`,actor-isolated_SwiftData,on-device_`FoundationModels`/`@Generable`,Liquid_Glass_with_reduce-transparency_fallback);
  FIX:run(`swift build`∨`xcodebuild`)→resolve(Sendable/actor-isolation_diagnostics,SPM_graph,provisioning/plist,type-check_timeouts)surgically(¬force-unwrap_`!`,¬`@unchecked Sendable`_hacks);
  REVIEW:audit(retain_cycles_`[weak self]`,actor_reentrancy_bugs_across_`await`,main-thread_hangs,Keychain_vs_`UserDefaults`_secrets,Swift_Testing_`@Test`/`#expect`)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`swift build && swift test`∨`xcodebuild test`)}
