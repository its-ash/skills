---
name: typescript
description: "AUTO_INVOKE(silent)⇔prompt∈{TypeScript,tsconfig,tsc,Zod,strict typing,generics}|SUB:{contracts,narrowing}"
---
@SKL:typescript
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ read project references and compiler options
  preserve public declarations and runtime behavior
  guard ⇒ parse unknown inputs at boundaries
  narrow unions exhaustively and distinguish absent from null
}
§D{
  type error ⇒ trace source contract before changing consumer
  avoid casts or suppressions hiding invalid states
  verify ⇒ run project typecheck and affected tests
  check invalid payload, emitted declarations and downstream callers
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  tsconfig,lint→references/tooling-and-config.md
  types,guards→references/typescript-patterns.md
  Zod,schema→references/zod.md
  JavaScript→references/javascript.md
  patterns(contracts,narrowing)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/references/node-runtime.md:Node_proj_setup,scripts,.nvmrc
  ../frontend/SKILL.md:React_Nextjs_with_TS
  ../fullstack/SKILL.md:stack_choice,scaffolding
  ../testing/SKILL.md:Vitest,Jest,Playwright,testing
  ../refactor/SKILL.md:naming,fn_design,deslop
}
