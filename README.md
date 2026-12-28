<div align="center">

# 🚀 OpenAI Embeddings

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

## Sample notebooks

- [01 한국어 장애 설명으로 영어 런북 검색](src/notebooks/01-runbooks.ipynb) · [Python](src/case01_runbooks/sample.py)
- [02 중복 이슈 후보 찾기](src/notebooks/02-duplicates.ipynb) · [Python](src/case02_duplicates/sample.py)
- [03 플랫폼 요청을 담당 팀으로 라우팅](src/notebooks/03-intent.ipynb) · [Python](src/case03_intent/sample.py)
- [04 자연어로 MCP 도구 후보 검색](src/notebooks/04-tools.ipynb) · [Python](src/case04_tools/sample.py)

Every notebook uses the same [Python runner](src/report.py). Offline fixtures demonstrate the workflow. Only live calls measure model performance.

```bash
cd src
uv sync --extra notebook
uv run pytest -q
uv run python report.py 2
uv run --extra notebook jupyter lab notebooks
```

## [Live notebooks](https://github.com/jyje/pilot-openai-embeddings/actions/workflows/live.yml)

Replace the Actions secret OPENAI_API_KEY. Run the workflow on main with a sample number. Preview is free. Use live for billable requests. Use public, synthetic inputs only. Artifacts expire after 14 days. Select publish to save completed live results to a separate results branch.

```bash
# Billable CLI example from src/
uv run python report.py 2 --mode live
```

text-embedding-3-small · $0.02 / 1M input tokens

[Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · Estimated from reported usage. Actual charges may differ.
