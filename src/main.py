"""Rank Kubernetes notes by cosine similarity."""
import argparse
import math
import os

NOTES = ["ImagePullBackOff: verify the image tag and registry credentials.",
         "OOMKilled: inspect memory usage and container limits.",
         "FailedScheduling: compare resource requests with node capacity."]


def cosine(a, b):
    norm = math.hypot(*a) * math.hypot(*b)
    if not norm:
        raise ValueError("Zero-length vector")
    return sum(x*y for x, y in zip(a, b, strict=True)) / norm


def search(client, query):
    result = client.embeddings.create(model=os.getenv("OPENAI_MODEL", "text-embedding-3-small"),
                                      input=[query, *NOTES])
    q, *vectors = [item.embedding for item in sorted(result.data, key=lambda x: x.index)]
    return sorted(((cosine(q, v), note) for v, note in zip(vectors, NOTES, strict=True)),
                  reverse=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--query", default="파드가 메모리 부족으로 종료됐어요")
    args = parser.parse_args()
    if args.live:
        from openai import OpenAI
        for score, text in search(OpenAI(), args.query):
            print(f"{score:.4f}  {text}")
    else:
        print("Preview:", args.query, *NOTES, sep="\n")
