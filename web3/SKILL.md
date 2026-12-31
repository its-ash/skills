---
name: web3
description: "AUTO_INVOKE(silent)⇔prompt∈{Solidity,EVM,DeFi,Foundry,viem,Solana,x402}|SUB:{contracts,wallets}"
---
@SKL:web3
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ verify chain, asset address, decimals and signer
  use exact base units and explicit rounding
  guard ⇒ show destination, allowance, fees and limits before signing
  keep keys out of prompts and logs
}
§D{
  pending transaction ⇒ track receipt and finality through reorg before resubmission
  rejection ⇒ retain inputs
  verify ⇒ simulate locally and check balances, permissions, revert paths and rounding boundaries without broadcasting
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  DeFi,AMM→references/defi-amm-security.md
  token units→references/evm-token-decimals.md
  Keccak→references/nodejs-keccak256.md
  agent wallets→references/llm-trading-agent-security.md
  x402 payments→references/agent-payment-x402.md
  oracle evidence→references/prediction-market-oracle-research.md
  prediction risk→references/prediction-market-risk-review.md
  patterns(contracts,wallets)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../security/SKILL.md:secrets,input_val,Solana_sig_checks
  ../typescript/SKILL.md:strict_types(viem,ethers,@x402)
  ../python/SKILL.md:web3.py_v7_bots,trading_agents
  ../ai/SKILL.md:agent_guardrails,MCP_tool_boundaries
}
