<div align="center">

# 🚀 OpenAI Embeddings

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

## 실제 사용 사례

- [01 한국어 장애 설명으로 영어 런북 검색](src/notebooks/01-runbooks.ipynb) · [Python](src/case01_runbooks/sample.py)
- [02 중복 이슈 후보 찾기](src/notebooks/02-duplicates.ipynb) · [Python](src/case02_duplicates/sample.py)
- [03 플랫폼 요청을 담당 팀으로 라우팅](src/notebooks/03-intent.ipynb) · [Python](src/case03_intent/sample.py)
- [04 자연어로 MCP 도구 후보 검색](src/notebooks/04-tools.ipynb) · [Python](src/case04_tools/sample.py)

모든 노트북이 공통 [Python 실행 코드](src/report.py)를 사용합니다. 모의 응답으로 먼저 실행하고 실제 API 응답과 비교하세요.

```bash
cd src
uv sync --extra notebook
uv run pytest -q
uv run python report.py 2
uv run --extra notebook jupyter lab notebooks
```

## [Live notebooks](https://github.com/jyje/pilot-openai-embeddings/actions/workflows/live.yml)

1. 저장소 Actions Secret `OPENAI_API_KEY`를 교체하세요. 키를 셀이나 실행 입력에 붙여 넣지 마세요.
2. Run workflow에서 main과 사례 번호를 선택하세요. preview는 무료이고 `live`는 과금됩니다.

실행된 노트북은 Actions 아티팩트로 14일간 보관됩니다. 공개 저장소이므로 공개 가능한 합성 데이터만 사용하세요. publish를 선택하면 완료된 유료 결과를 별도 results 브랜치에 게시합니다. 기본 CI는 키가 없어도 실행됩니다.

```bash
# Billable CLI example from src/
uv run python report.py 2 --mode live
```

text-embedding-3-small · $0.02 / 1M input tokens

[Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · 토큰 사용량 기반 추정치이며 실제 청구액과 차이가 날 수 있습니다.

## 전체 실제 API 검증

[GitHub Actions](https://github.com/jyje/pilot-openai-embeddings/actions/workflows/live-verification.yml)에서 4개 사례를 실제 OpenAI API로 실행합니다. 실행 요약의 영구 보고서에서 전체 입력, 실제 응답, reasoning 요약 제공 여부, 판정 기준을 확인할 수 있습니다.

이전 실행은 [01번 오프라인 미리보기](https://github.com/jyje/pilot-openai-embeddings/actions/runs/52410090139)을 다뤘습니다. 전체 워크플로에서는 모든 사례를 같은 기록 형식으로 다시 실행합니다. [검증 방법](https://github.com/jyje/pilot-openai-llm/tree/main/verification)
