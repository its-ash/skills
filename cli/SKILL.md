---
name: cli
description: "AUTO_INVOKE(silent)⇔prompt∈{CLI design,subcommands,flags,TTY,stdin,exit codes}|SUB:{arguments,streams}"
---
@SKL:cli
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ define usage, config precedence and exit status
  validate inputs before writes
  guard ⇒ stdout=data
  stderr=diagnostics+remedy
  pipes ⇒ no color, prompts or spinners
}
§D{
  batch failure ⇒ identify failed paths and exit nonzero
  interrupt ⇒ clean temporary files
  verify ⇒ compare interactive, piped and invalid input
  dry run ⇒ zero writes
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  patterns(arguments,streams)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/references/node-runtime.md:Node/Bun_CLI_entrypoints
  ../python/SKILL.md:Python_CLI_uv_packaging
  ../go/SKILL.md:Go_CLI_binaries
  ../rust/SKILL.md:Rust_CLI_clap
  ../refactor/SKILL.md:error_handling_standards
}
