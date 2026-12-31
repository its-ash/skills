---
name: swift
description: "AUTO_INVOKE(silent)⇔prompt∈{Swift,SwiftUI,UIKit,Xcode,SwiftData,Swift concurrency}|SUB:{Apple apps,actors}"
---
@SKL:swift
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ read deployment target and isolation settings
  match existing observation model
  guard ⇒ bind task lifetime to owner
  isolate UI updates and avoid blocking main actor
}
§D{
  view disappears ⇒ cancel obsolete work
  reentry after await ⇒ recheck state before mutation
  verify ⇒ run swift test or selected Xcode scheme
  check VoiceOver, Dynamic Type, background return and navigation
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  views,state→references/swiftui-patterns.md
  actors,Sendable→references/swift-concurrency.md
  actor storage→references/swift-actor-persistence.md
  protocols,DI→references/swift-protocol-di-testing.md
  FoundationModels→references/foundation-models-on-device.md
  Liquid Glass→references/liquid-glass-design.md
  patterns(Apple apps,actors)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../design/references/mobile-design.md:iOS_Android_conventions,touch_targets,layouts
  ../flutter/SKILL.md:cross_platform_alt,platform_channels→Swift
  ../react/references/react-native.md:cross_platform_alt+Expo
  ../testing/SKILL.md:general_TDD,test_structure
  ../security/SKILL.md:Keychain,secrets,input_validation
}
