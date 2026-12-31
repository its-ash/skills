---
name: python
description: "AUTO_INVOKE(silent)⇔prompt∈{Python,pyproject.toml,uv,asyncio,Pydantic,pytest}|SUB:{packages,async}"
---
@SKL:python
§R{
  scope=requested behavior ∩ project constraints
  task ⇒ respect requires-python, lockfile and configured checks
  validate external data at boundaries
  guard ⇒ close resources with context managers
  preserve exception causes and cancellation
}
§D{
  blocking I/O in event loop ⇒ async client or bounded offload
  batch failure ⇒ identify failed items
  verify ⇒ run configured lint, type checks and targeted pytest in project environment
  exercise timeout and empty input
  unchecked ⇒ report gap + risk
}
§REF{
  need detail ⇒ select closest file
  uv,pyproject→references/project-setup.md
  typing,async→references/python-patterns.md
  pytest→references/python-testing.md
  Windows packaging→references/windows-installer.md
  patterns(packages,async)→references/implementation.md
}
§REL{
  affected boundary only, depth=1
  ../backend/references/fastapi.md:FastAPI_endpoints,Pydantic_v2,SQLAlchemy_async
  ../backend/references/django.md:Django,DRF,Celery,Channels
  ../backend/SKILL.md:API_design,services,resilience
  ../testing/SKILL.md:cross_lang_unit_test_patterns
  ../ai/references/ml-production-overview.md:ML_pipelines,PyTorch,serving
  ../devops/SKILL.md:Docker,CI_CD,deployment
  ../security/SKILL.md:auth,secrets,injection,OWASP
}
