import argparse
import json
import os
from importlib import import_module
from time import perf_counter

from case01_runbooks.main import cosine

CASES = ["case01_runbooks", "case02_duplicates", "case03_intent", "case04_tools"]
MODEL = "text-embedding-3-small"


def preview(case):
    docs, queries, _ = sample(case)
    return {"candidates": docs, "queries": queries}


def execute(case, client, mode, batch_id):
    if mode not in ("offline", "live"):
        raise ValueError("Use live or offline")
    docs, queries, expected = sample(case)
    stats = {}
    if client:
        start = perf_counter()
        result = client.embeddings.create(model=MODEL, input=docs + queries)
        stats = dict(seconds=round(perf_counter() - start, 4), **usage(result.usage.prompt_tokens))
        vectors = [item.embedding for item in sorted(result.data, key=lambda x: x.index)]
    else:
        vectors = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 8, 2], [9, 2, 1], [1, 3, 7]]
    rows = []
    for q, v, target in zip(queries, vectors[3:], expected, strict=True):
        scores = [cosine(v, d) for d in vectors[:3]]
        ranking = sorted(range(3), key=scores.__getitem__, reverse=True)
        rows.append(
            {
                "query": q,
                "correct": ranking[0] == target,
                "expected": docs[target],
                "ranking": [(docs[i], round(scores[i], 5)) for i in ranking],
            }
        )
    return dict(rows=rows, **stats)


def sample(case):
    return import_module(CASES[case - 1] + ".sample").DATA


def usage(tokens, cached=0, output=0, batch=False, writes=0):
    # USD per million tokens, standard rates. Batch text jobs use a 50% discount.
    price = (
        tokens * 0.02
        if MODEL.startswith("text-embedding")
        else (tokens - cached - writes) * 0.10 + cached * 0.01 + writes * 0.125 + output * 0.50
    )
    return {
        "cache_write_tokens": writes,
        "input_tokens": tokens,
        "cached_tokens": cached,
        "output_tokens": output,
        "estimated_usd": round(price * (0.5 if batch else 1) / 1e6, 10),
    }


def run(case, mode="offline", batch_id=""):
    client = None
    if mode != "offline":
        key = os.getenv("OPENAI_API_KEY", "").strip()
        if not key or key == "DUMMY_REPLACE_ME":
            raise ValueError("Replace the placeholder OPENAI_API_KEY before a live run")
        from openai import OpenAI

        client = OpenAI(max_retries=0, timeout=60)
    return dict(case=case, model=MODEL, mode=mode, **execute(case, client, mode, batch_id))


def summarize(result):
    rows = result.get("rows", [])
    if result["mode"] == "offline":
        print("모의 결과 · API 비용 없음")
    measured = [r for r in rows if "estimated_usd" in r]
    if measured:
        print(
            f"Estimated USD (reported usage only): {sum(r['estimated_usd'] for r in measured):.10f}"
        )
    for group in sorted({r["group"] for r in rows if "group" in r}):
        subset = [r for r in rows if r.get("group") == group]
        tokens = sum(r.get("input_tokens", 0) for r in subset)
        if tokens:
            print(
                group,
                "cached share",
                format(sum(r["cached_tokens"] for r in subset) / tokens, ".1%"),
            )
    if rows and "correct" in rows[0]:
        print("Top-1", sum(r["correct"] for r in rows), "/", len(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case", type=int, choices=range(1, 5))
    parser.add_argument(
        "--mode", choices=["offline", "live", "submit", "collect"], default="offline"
    )
    parser.add_argument("--batch-id", default="")
    args = parser.parse_args()
    data = run(args.case, args.mode, args.batch_id)
    print(json.dumps(data, ensure_ascii=False, indent=2))
    summarize(data)
