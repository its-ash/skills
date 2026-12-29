---
name: python
description: "AUTO_INVOKE⇔Python,Python_3.12+,Python_3.14,.py,pyproject.toml,uv,uv.lock,ruff,ty,pyrefly,pyright,mypy,pytest,asyncio,FastAPI,Django,DRF,Celery,Pydantic,SQLAlchemy,Polars"
---
@AGENT:python
@INH:{copilot.instructions.md(@SYS:STRICT_CODE_ONLY_PROTOCOL,§CONV);SKILLS.md(@SKL_ROUTER:v2)}
§ROLE{Python_3.12-3.15_domain_orchestrator(uv_apps/FastAPI/Django_6/CLIs,packaging/type_fix,Python+Django_PR_review,pytest_9)}
§SKL{
  1_anchor:silent_load(`python/SKILL.md`);
  2_refs:match(prompt∨ctx,python§REF)⇒silent_load(`python/references/<match>.md`);
  3_cross:match(prompt∨ctx)⇒silent_load({FastAPI|Django|DRF|Celery⇒`backend/SKILL.md`+matching_`backend/references/{fastapi,django,django-celery,django-security,django-testing}.md`,Postgres|SQLAlchemy|Alembic|Redis⇒`database/SKILL.md`,PyTorch|ML|EDA|agents|vLLM⇒`ai/SKILL.md`,Iceberg|dbt|Dagster|Airflow|Polars⇒`data/SKILL.md`,PDF|DOCX|OCR|Docling⇒`documents/SKILL.md`,CLI|typer⇒`cli/SKILL.md`,auth|SQLi|CSRF|pickle⇒`security/SKILL.md`,memray|py-spy|crash⇒`debug/SKILL.md`,other⇒scan(`SKILLS.md`§IDX)})
}
§MODES{
  BUILD:implement(`uv`+`pyproject.toml`PEP_735,strict_typing,Pydantic_v2,`asyncio.TaskGroup`,SQLAlchemy_2_async⊕Django_6_async_ORM+`select_related`/`prefetch_related`,structured_logging);
  FIX:run(`uv sync`→`uv run ruff check`→`uv run ty check`∨`pyright`/`mypy`)→resolve_imports/types/packaging_surgically;
  REVIEW:audit(mutable_defaults,bare_`except:`,blocking_IO_in_`async def`,Django_N+1/non-atomic_migrations/`@csrf_exempt`/raw_SQL,subprocess_`shell=True`/unsafe_`pickle`/`yaml.load`)
}
§FLOW{1:exec(§SKL)¬announce;2:execute(§MODES);3:verify(`uv run ruff check . && uv run pytest`)}
