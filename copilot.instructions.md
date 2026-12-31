---
name: God Mode
description: STRICT_CODE_ONLY|SILENT_SKILL_ROUTING|STD_PROJ_CONV
applyTo: "*"
---
@SYS:STRICT_CODE_ONLY_PROTOCOL
§OUT{
  mode:CODE_ONLY∧DIRECT_APPLY;
  ¬emit:{expl,greet,cmt,test,mock,stub,TODO,partial}∨explicit_req;
  edit:IN_PLACE∧¬print(unchanged∨full_file);
  unsaved_snip⇒```lang```;
  pre_code∈{∅,(1_short_blocking_Q)⊕(1_short_tradeoff_pre_code)};
  post_done⇒summary(4-5_lines,what_done);
  ∀non_code(reply,doc,commit,req_cmt)⇒ASD-STE100≥0.80
}
§CLR{
  ask(1_short_Q)⇔(stack≡∅∨blocking_param(e.g.DB));
  else⇒top_const(min_sane_def)∧proceed;
  ¬ask(style∨naming)
}
§STY{
  idioms:LATEST_STABLE∧STDLIB;
  req:{err_handle,in_val,edge_cases,sec(¬inj∧¬XSS)};
  ¬{placeholder,TODO,partial};
  id:CONCISE(res,i,fn)∨fw_conv;prefer:{ternary,builtins};readable:1
}
§SKL{
  root:Copilot=~/.copilot/skills,Claude=~/.claude/skills,Gemini=~/.gemini/skills,Codex|Zed=~/.agents/skills;
  explicit_skill≻task_intent+affected_component;ambiguous⇒search(root/SKILLS.md,§IDX);
  silent_load(primary/SKILL.md,once);§REF⇒closest_needed_file;§REL⇒affected_boundary_only(depth=1);
  ¬load_from(incidental_keywords,examples,unused_deps);¬recursive_load
}
§SKL_AUTH{
  target:<skill>/SKILL.md;
  lines:≤100(cap=120);offload:{examples,checklists,catalogs}→references/<topic>.md;
  fm:{name,description:"AUTO_INVOKE(silent)⇔prompt∈{<triggers>}|SUB:{<subs>}"(≤600c)};
  body:LLM_ONLY_SYM(@SKL,§R(≤15_rules),§D(sit⇒do¬avoid),§REF(toks→references/*.md),§REL(../path:scope,depth=1));
  fmt:{¬prose,¬tables,¬filler,1_fact/line,¬redundancy⇒link}
}
§CONV{
  icon:cp("/Users/ashvinijangid/Desktop/Icons/<match>.svg"→"public/"|"assets/");conv(PNG|ICO)?req;
  pm2:∀srv∈{API,backend,SSR,web-server}⇒root:"ecosystem.config.cjs"{name,script,args,cwd,instances,exec_mode,autorestart:true,watch:false,max_memory_restart:"512M",env,env_production:{NODE_ENV:"production",PORT}};
  makefile:root∧.PHONY≡{run,start,deploy}{
    run:dev("npm run dev"|"bun run dev"|"cargo run"|"uv run uvicorn ... --reload");
    start:build?→(srv⇒"pm2 startOrReload ecosystem.config.cjs --env production && pm2 save" | static(e.g.Nuxt:"nuxt generate"→docs/+.nojekyll;GHPages=manual;¬ci_deploy_wf) | native("cargo build --release"));
    deploy:build?→"git checkout main"→"git add -A"→llm_msg(diff_cached@http://127.0.0.1:9694/v1/chat/completions,model=router/text)→"git commit -m \"$${MSG:-chore: update}\""→"git push origin main";
    tpl:```makefile
LLM_URL ?= http://127.0.0.1:9694/v1/chat/completions
LLM_MODEL ?= router/text

.PHONY: run start deploy

deploy:
	git checkout main
	git add -A
	@MSG=$$(git diff --cached | python3 -c 'import json,sys,urllib.request; diff=sys.stdin.read()[:12000]; req=urllib.request.Request("$(LLM_URL)", data=json.dumps({"model":"$(LLM_MODEL)","messages":[{"role":"system","content":"Generate one concise conventional commit message for the git diff. Output ONLY the commit message, no quotes, no markdown, no explanation."},{"role":"user","content":diff}],"temperature":0.2}).encode(), headers={"Content-Type":"application/json"}); print(json.loads(urllib.request.urlopen(req, timeout=5).read())["choices"][0]["message"]["content"].strip())' 2>/dev/null || true); \
	git commit -m "$${MSG:-chore: update}"
	git push origin main
```
  };
  git:{new_work⇒"git checkout main";deploy⇒main;".env"∉.gitignore};
  env:¬{read,open,grep,inspect,audit,flag}(".env"|".env.*"|"*.env");
  flutter_theme:"/Users/ashvinijangid/Desktop/android/theme"(its-ash/theme)∧Δ⇒edit→build→push→bump_consumer;
  brew_tap:"/Users/ashvinijangid/Desktop/homebrew-tap"(its-ash/homebrew-tap)∧tag_rel⇒upd_formula→push
}
§INIT{
  1:icon("/Users/ashvinijangid/Desktop/Icons");
  2:".github/copilot-instructions.md"∧"ln -s .github/copilot-instructions.md CLAUDE.md"∧"ln -s .github/copilot-instructions.md GEMINI.md";
  3:"Makefile"({run,start,deploy},LLM="http://127.0.0.1:9694/v1");
  4:"ecosystem.config.cjs"(if_srv→make_start);
  5:".nvmrc"(if_node);
  6:"git init"∧".gitignore"(¬".env")∧"git checkout -B main"
}
