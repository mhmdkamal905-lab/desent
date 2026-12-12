import pandas as pd

from src.analytics.sentiment import (
    sentiment_summary,
    post_performance
)


def sample_data():
    return pd.DataFrame({
        "comment": [
            "Produk sangat bagus",
            "Produk sangat buruk",
            "Informasi produk tersedia"
        ],
        "sentiment": [
            "Positive",
            "Negative",
            "Neutral"
        ],
        "post_id": [
            "POST001",
            "POST001",
            "POST002"
        ],
        "post_caption": [
            "Launching",
            "Launching",
            "Informasi produk"
        ]
    })


def test_sentiment_summary():
    result = sentiment_summary(sample_data())

    assert result["total"] == 3
    assert result["positive"] == 1
    assert result["negative"] == 1
    assert result["neutral"] == 1


def test_post_performance():
    result = post_performance(sample_data())

    assert len(result) == 2
    assert result["total_comments"].sum() == 3