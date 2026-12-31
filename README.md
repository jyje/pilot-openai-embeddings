<div align="center">

# 🚀 OpenAI Embeddings

Rank multilingual runbooks, issues, platform requests, and MCP tools with cosine similarity.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-text--embedding--3--small-10A37F)](https://developers.openai.com/api/docs/models/text-embedding-3-small)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [Notebooks](#sample-notebooks) · [Full verification](#full-live-verification) · [Public index](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**4/4** scenarios passed · [Latest successful CI](https://github.com/jyje/pilot-openai-embeddings/actions/runs/52426963335/attempts/1) · [Public report](https://github.com/jyje/pilot-openai-embeddings/tree/verification/52426963335-1)
<!-- verification:latest:end -->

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

### Results from live embeddings

The application ranks the returned vectors using cosine similarity. All **12 queries** ranked the expected candidate first. The table quotes one measured result from each case, with scores rounded to five decimals. [Case-by-case evidence and raw vectors](https://github.com/jyje/pilot-openai-embeddings/tree/verification/52426963335-1)

| Case | Original query | Top-ranked candidate | Cosine similarity |
|---|---|---|---:|
| 01 Runbook search | 메모리 부족으로 종료 | Inspect OOMKilled memory limits | 0.32264 |
| 02 Duplicate issue | 한글 PDF 글자가 사라져요 | PDF export missing Korean characters | 0.52596 |
| 03 Request routing | 배포를 이전 버전으로 되돌려주세요 | Delivery: rollbacks and deployment history | 0.27942 |
| 04 Tool discovery | 최근 컨테이너 로그 | get_logs: read container log messages | 0.30190 |

**Weak matches from the same run.** For `메모리 부족으로 종료`, `Check image registry credentials` came last at **0.12366**. For `최근 컨테이너 로그`, `query_metrics: fetch Prometheus time series` scored **0.22687** and ranked second behind `get_logs` at **0.30190**. These are observed lower-ranked candidates. This run had no failed top-1 queries.
