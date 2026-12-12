from pathlib import Path

import joblib

from config import MODEL_DIR

from src.preprocessing.cleaning import clean_text
from src.preprocessing.normalizer import normalize_text


MODEL_PATH = MODEL_DIR / "sentiment_model.pkl"


def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Model belum tersedia. "
            "Silakan lakukan training terlebih dahulu."
        )

    return joblib.load(MODEL_PATH)


def predict_sentiment(text: str, model=None):

    if not isinstance(text, str) or not text.strip():
        raise ValueError("Komentar tidak boleh kosong.")

    if model is None:
        model = load_model()

    cleaned = clean_text(text)
    processed = normalize_text(cleaned)

    if not processed.strip():
        raise ValueError(
            "Komentar tidak memiliki teks yang dapat dianalisis."
        )

    prediction = model.predict([processed])[0]

    confidence = None

    # Only show probability when the model supports it.
    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba([processed])[0]

        confidence = float(max(probabilities))

    return {

        "original_comment": text,

        "processed_comment": processed,

        "sentiment": prediction,

        "confidence": confidence

    }


def predict_batch(comments, model=None):

    if model is None:
        model = load_model()

    results = []

    for comment in comments:

        try:

            result = predict_sentiment(
                str(comment),
                model
            )

            results.append(result)

        except ValueError:

            results.append({

                "original_comment": str(comment),

                "processed_comment": "",

                "sentiment": "Unknown",

                "confidence": None

            })

    return results