import json
from pathlib import Path

import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)

from config import MODEL_DIR, REQUIRED_COLUMNS
from src.preprocessing.cleaning import clean_text
from src.preprocessing.normalizer import normalize_text


RANDOM_STATE = 42

LABELS = ["Positive", "Negative", "Neutral"]

MINIMUM_SAMPLES = 30


def prepare_dataset(df: pd.DataFrame):

    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(
            f"Kolom dataset tidak lengkap: {missing}"
        )

    data = df.copy()

    data["comment"] = data["comment"].fillna("").astype(str)

    data["sentiment"] = (
        data["sentiment"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.title()
    )

    data = data[
        data["comment"].str.strip().ne("")
        & data["sentiment"].isin(LABELS)
    ]

    data = data.drop_duplicates(
        subset=["comment"]
    ).reset_index(drop=True)

    data["processed_comment"] = (
        data["comment"]
        .apply(clean_text)
        .apply(normalize_text)
    )

    data = data[
        data["processed_comment"].str.strip().ne("")
    ]

    if len(data) < MINIMUM_SAMPLES:
        raise ValueError(
            f"Minimal {MINIMUM_SAMPLES} komentar diperlukan."
        )

    class_counts = data["sentiment"].value_counts()

    if len(class_counts) != 3:
        raise ValueError(
            "Dataset harus memiliki ketiga kelas: "
            "Positive, Negative, dan Neutral."
        )

    if class_counts.min() < 2:
        raise ValueError(
            "Setiap kelas minimal memiliki 2 data."
        )

    return data


def build_models():

    return {

        "Naive Bayes": MultinomialNB(),

        "Logistic Regression": LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=RANDOM_STATE
        ),

        "SVM": LinearSVC(
            class_weight="balanced",
            random_state=RANDOM_STATE
        )

    }


def create_pipeline(classifier):

    return Pipeline([

        (
            "tfidf",
            TfidfVectorizer(
                ngram_range=(1, 2),
                max_features=15000,
                sublinear_tf=True,
                min_df=1
            )
        ),

        ("classifier", classifier)

    ])


def train_all_models(df: pd.DataFrame):

    data = prepare_dataset(df)

    X = data["processed_comment"]
    y = data["sentiment"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=RANDOM_STATE,
        stratify=y
    )

    results = []
    trained_models = {}

    for model_name, classifier in build_models().items():

        pipeline = create_pipeline(classifier)

        pipeline.fit(X_train, y_train)

        predictions = pipeline.predict(X_test)

        metrics = {

            "model": model_name,

            "accuracy": accuracy_score(
                y_test, predictions
            ),

            "precision": precision_score(
                y_test,
                predictions,
                average="macro",
                zero_division=0
            ),

            "recall": recall_score(
                y_test,
                predictions,
                average="macro",
                zero_division=0
            ),

            "f1_score": f1_score(
                y_test,
                predictions,
                average="macro",
                zero_division=0
            ),

            "classification_report": classification_report(
                y_test,
                predictions,
                labels=LABELS,
                output_dict=True,
                zero_division=0
            )

        }

        results.append(metrics)

        trained_models[model_name] = pipeline

    # Compare models using macro F1 score.
    best_result = max(
        results,
        key=lambda item: item["f1_score"]
    )

    best_model_name = best_result["model"]

    best_model = trained_models[best_model_name]

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    # Save model
    joblib.dump(
        best_model,
        MODEL_DIR / "sentiment_model.pkl"
    )

    # Save evaluation results
    summary = {

        "best_model": best_model_name,

        "dataset_size": len(data),

        "training_size": len(X_train),

        "testing_size": len(X_test),

        "results": results

    }

    with open(
        MODEL_DIR / "training_results.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            summary,
            file,
            indent=4,
            ensure_ascii=False
        )

    return summary, trained_models