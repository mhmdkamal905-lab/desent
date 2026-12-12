import json
import pandas as pd

from config import MODEL_DIR


RESULT_PATH = MODEL_DIR / "training_results.json"


def load_evaluation():
    if not RESULT_PATH.exists():
        return None

    try:
        with open(RESULT_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return None


def get_comparison_table(results):
    if not results:
        return pd.DataFrame()

    return pd.DataFrame(results.get("metrics", []))


def get_best_model(results):
    if not results:
        return None

    return results.get("best_result")