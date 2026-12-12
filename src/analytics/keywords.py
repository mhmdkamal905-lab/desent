from collections import Counter

import pandas as pd

from src.preprocessing.cleaning import clean_text
from src.preprocessing.normalizer import normalize_text


def extract_keywords(data, sentiment="All", limit=20):
    if data.empty or "comment" not in data.columns:
        return pd.DataFrame(columns=["keyword", "frequency"])

    filtered = data.copy()

    if sentiment != "All":
        filtered = filtered[
            filtered["sentiment"] == sentiment
        ]

    words = []

    for comment in filtered["comment"].dropna().astype(str):
        processed = normalize_text(clean_text(comment))

        words.extend([
            word for word in processed.split()
            if len(word) > 2
        ])

    frequencies = Counter(words).most_common(limit)

    return pd.DataFrame(
        frequencies,
        columns=["keyword", "frequency"]
    )