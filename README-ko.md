<div align="center">

# 🚀 OpenAI Embeddings

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

한국어 질문과 영어 Kubernetes 문서 3건을 한 번에 임베딩하고 코사인 유사도로 정렬합니다.

## 오프라인 미리보기와 테스트

```sh
cd src
python3.12 main.py
uv sync --extra notebook
uv run pytest -q
```

## 실제 API 실행

uv를 설치하고 환경 변수 `OPENAI_API_KEY`를 설정하세요. 실제 요청에는 비용이 발생합니다. 모델은 `OPENAI_MODEL`로 변경할 수 있습니다.

```sh
uv run main.py --live --query "메모리 부족으로 종료된 파드"
```

[실험 기록](docs/00-research-plan.md) · [OpenAI Embeddings](https://developers.openai.com/api/docs/guides/embeddings)

<!-- case -->
## 한국어 장애 설명으로 영어 런북 검색

[주피터에서 실행](src/notebooks/01-runbooks.ipynb) · [Python](src/case01_runbooks/main.py) · [CI](https://github.com/jyje/pilot-openai-embeddings/actions/workflows/ci.yml)

```sh
# From src/
uv run --extra notebook jupyter lab notebooks/01-runbooks.ipynb
```

기본값은 모의 응답입니다. 실제 호출은 OPENAI_API_KEY를 환경 변수로 설정한 뒤 LIVE를 True로 바꾸세요. 노트북 실행 결과에 키를 저장하지 마세요.
