"""Raccord entre l'API et le modèle entraîné au TP2."""

import logging
import os
from pathlib import Path

from sentiment_app.predict import charger_modele
from sentiment_app.predict import predict as predict_model

logger = logging.getLogger("sentiment_api")
MODEL_PATH = Path(os.getenv("MODEL_PATH", "models/sentiment.joblib"))


class SentimentClassifier:
    """Interface du modèle de sentiment."""

    model_name = "tfidf-logreg (TP2, models/sentiment.joblib)"

    def __init__(self):
        charger_modele()
        logger.info("Modèle de sentiment chargé")

    def predict(self, text: str) -> dict:
        result = predict_model(text)

        score = result["score"]
        label = result["label"].upper()

        if score < 0.60:
            label = "INDETERMINE"

        return {
            "label": label,
            "score": score,
            "text": text[:100],
        }


def load_model():
    """Charge le classificateur."""
    return SentimentClassifier()