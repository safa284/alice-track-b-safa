import json
from pathlib import Path

import joblib

MODELS_DIR = Path(__file__).resolve().parent.parent.parent / "models"


class ModelBundle:
    """Loads the trained model, scaler and feature list once, and reuses them."""

    def __init__(self):
        self.model = joblib.load(MODELS_DIR / "rul_model.pkl")
        self.scaler = joblib.load(MODELS_DIR / "scaler.pkl")
        with open(MODELS_DIR / "feature_cols.json") as f:
            self.feature_cols = json.load(f)

    def predict_rul(self, features: dict) -> float:
        missing = [c for c in self.feature_cols if c not in features]
        if missing:
            raise KeyError(f"Missing features: {missing}")

        row = [[features[c] for c in self.feature_cols]]
        row_scaled = self.scaler.transform(row)
        prediction = self.model.predict(row_scaled)[0]
        return float(prediction)


def rul_to_risk(rul: float) -> str:
    if rul < 30:
        return "High"
    elif rul < 70:
        return "Medium"
    return "Low"


def recommendation(risk: str) -> str:
    return {
        "High": "Prioritise this engine for inspection.",
        "Medium": "Schedule a closer check soon.",
        "Low": "No immediate action needed.",
    }[risk]