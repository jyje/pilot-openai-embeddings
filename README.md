<div align="center">

# 🚀 OpenAI Embeddings

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

## Sample notebooks

- [01 Find English runbooks from Korean incident descriptions](src/notebooks/01-runbooks.ipynb) · [Python](src/case01_runbooks/sample.py)
- [02 Find potential duplicate issues](src/notebooks/02-duplicates.ipynb) · [Python](src/case02_duplicates/sample.py)
- [03 Route platform requests to the responsible team](src/notebooks/03-intent.ipynb) · [Python](src/case03_intent/sample.py)
- [04 Find MCP tools from natural-language queries](src/notebooks/04-tools.ipynb) · [Python](src/case04_tools/sample.py)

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

## Full live verification

[GitHub Actions](https://github.com/jyje/pilot-openai-embeddings/actions/workflows/live-verification.yml) runs all 4 cases against the live OpenAI API. Each run summary links to a permanent public report with the complete input, observed response, reasoning-summary availability, and acceptance criteria.

The earlier run covered [case 01 preview](https://github.com/jyje/pilot-openai-embeddings/actions/runs/52410090139). The full workflow repeats every case with the same evidence format. [Verification method](https://github.com/jyje/pilot-openai-llm/tree/main/verification)
