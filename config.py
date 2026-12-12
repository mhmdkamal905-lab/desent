
from pathlib import Path

# DESENT ROOT DIRECTORY
BASE_DIR = Path(__file__).resolve().parent

# APPLICATION
APP_NAME = "DESENT"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Instagram Sentiment Analysis Platform"

# DATA DIRECTORY
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
SAMPLE_DATA_DIR = DATA_DIR / "sample"

# MACHINE LEARNING
MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "sentiment_model.pkl"

# SUPPORTED SENTIMENTS
SENTIMENT_LABELS = [
    "Positive",
    "Neutral",
    "Negative"
]

# DATASET
REQUIRED_COLUMNS = [
    "comment",
    "sentiment"
]

# CREATE DIRECTORIES
for directory in [
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    SAMPLE_DATA_DIR,
    MODEL_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)