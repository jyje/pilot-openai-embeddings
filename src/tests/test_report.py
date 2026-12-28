import pytest

import report


def test_dummy(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "DUMMY_REPLACE_ME")
    with pytest.raises(ValueError, match="placeholder"):
        report.run(1, "live")


def test_estimate():
    if report.MODEL.startswith("text-embedding"):
        assert report.usage(1000)["estimated_usd"] == pytest.approx(0.00002)
    else:
        assert report.usage(1000, 200, 10, writes=100)["estimated_usd"] == pytest.approx(0.0000895)
        assert report.usage(1000, batch=True)["estimated_usd"] == pytest.approx(0.00005)


def test_live_ranking():
    from unittest.mock import Mock

    client = Mock()
    response = client.embeddings.create.return_value
    response.usage.prompt_tokens = 80
    vectors = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    response.data = [
        Mock(index=i, embedding=v)
        for i, v in enumerate(vectors + [vectors[2], vectors[0], vectors[1]])
    ]
    result = report.execute(2, client, "live", "")
    assert all(r["correct"] for r in result["rows"])
    assert result["estimated_usd"] == pytest.approx(0.0000016)
