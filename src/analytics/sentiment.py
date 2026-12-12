import pandas as pd

SENTIMENTS = ["Positive", "Negative", "Neutral"]


def prepare_analysis_data(df):
    if df is None or df.empty:
        raise ValueError("Dataset belum tersedia.")

    if "comment" not in df.columns:
        raise ValueError("Kolom comment wajib tersedia.")

    data = df.copy()
    data["comment"] = data["comment"].fillna("").astype(str)
    data = data[data["comment"].str.strip() != ""]

    # Gunakan hasil prediksi batch jika tersedia.
    if "predicted_sentiment" in data.columns:
        data["sentiment"] = data["predicted_sentiment"]

    # Normalisasi label.
    if "sentiment" in data.columns:
        data["sentiment"] = (
            data["sentiment"].astype(str).str.strip().str.capitalize()
        )
        data.loc[
            ~data["sentiment"].isin(SENTIMENTS), "sentiment"
        ] = None

    # Prediksi hanya jika masih ada label yang kosong.
    if "sentiment" not in data.columns or data["sentiment"].isna().any():
        from src.models.prediction import predict_batch

        from src.models.prediction import load_model
        model = load_model()

        missing = (
            data["sentiment"].isna()
            if "sentiment" in data.columns
            else pd.Series(True, index=data.index)
        )

        predictions = predict_batch(
            data.loc[missing, "comment"].tolist(),
            model=model
        )

        if "sentiment" not in data.columns:
            data["sentiment"] = None

        data.loc[missing, "sentiment"] = predictions["sentiment"].values

    data = data[data["sentiment"].isin(SENTIMENTS)].copy()

    if "post_id" not in data.columns:
        data["post_id"] = "POST-UNASSIGNED"

    data["post_id"] = (
        data["post_id"].fillna("POST-UNASSIGNED").astype(str)
    )

    if "post_caption" not in data.columns:
        data["post_caption"] = "Caption tidak tersedia"

    data["post_caption"] = (
        data["post_caption"].fillna("Caption tidak tersedia").astype(str)
    )

    if "created_at" in data.columns:
        data["created_at"] = pd.to_datetime(
            data["created_at"], errors="coerce"
        )

    if "like_count" in data.columns:
        data["like_count"] = pd.to_numeric(
            data["like_count"], errors="coerce"
        ).fillna(0)

    return data.reset_index(drop=True)


def sentiment_summary(data):
    counts = (
        data["sentiment"]
        .value_counts()
        .reindex(SENTIMENTS, fill_value=0)
    )

    total = int(counts.sum())

    return {
        "total": total,
        "positive": int(counts["Positive"]),
        "negative": int(counts["Negative"]),
        "neutral": int(counts["Neutral"]),
        "positive_rate": (
            float(counts["Positive"] / total * 100) if total else 0
        ),
        "negative_rate": (
            float(counts["Negative"] / total * 100) if total else 0
        ),
        "neutral_rate": (
            float(counts["Neutral"] / total * 100) if total else 0
        )
    }


def post_performance(data):
    grouped = (
        data.groupby("post_id")
        .agg(
            total_comments=("comment", "count"),
            positive=("sentiment", lambda x: (x == "Positive").sum()),
            negative=("sentiment", lambda x: (x == "Negative").sum()),
            neutral=("sentiment", lambda x: (x == "Neutral").sum()),
            caption=("post_caption", "first")
        )
        .reset_index()
    )

    grouped["positive_rate"] = (
        grouped["positive"] / grouped["total_comments"] * 100
    )

    grouped["negative_rate"] = (
        grouped["negative"] / grouped["total_comments"] * 100
    )

    return grouped.sort_values(
        "total_comments", ascending=False
    ).reset_index(drop=True)


def timeline_performance(data):
    if "created_at" not in data.columns:
        return pd.DataFrame()

    timeline = data.dropna(subset=["created_at"]).copy()

    if timeline.empty:
        return pd.DataFrame()

    timeline["date"] = timeline["created_at"].dt.date

    return (
        timeline.groupby(["date", "sentiment"])
        .size()
        .reset_index(name="total")
    )