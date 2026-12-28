<div align="center">

# 🚀 OpenAI Embeddings

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

Rank three English Kubernetes notes for a Korean query using cosine similarity.

## Offline preview and tests

```sh
cd src
python3.12 main.py
python3.12 -m unittest -v
```

## Live API run

Install uv and set OPENAI_API_KEY in your environment. Live requests incur charges. Override the default model with OPENAI_MODEL.

```sh
uv run main.py --live --query "메모리 부족으로 종료된 파드"
```

[Experiment notes (KO)](docs/00-research-plan.md) · [OpenAI Embeddings](https://developers.openai.com/api/docs/guides/embeddings)
