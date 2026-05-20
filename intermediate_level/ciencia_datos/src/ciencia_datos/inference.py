"""
Model inference.
"""

from pathlib import Path

import joblib
import pandas as pd

# =========================================================
# 📁 PATHS
# =========================================================

BASE_DIR = Path(__file__).parent
JOBLIB_FILE = BASE_DIR / "models" / "classifier.joblib"


def load_model():
    """
    Carga modelo serializado.
    """

    model = joblib.load(
        JOBLIB_FILE,
    )

    return model


def predict_purchase() -> None:
    """
    Ejecuta inferencia.
    """

    model = load_model()

    customer = pd.DataFrame(
        [
            {
                "age": 42,
                "salary": 85000,
            }
        ]
    )

    prediction = model.predict(
        customer,
    )

    print(
        f"Predicción: " f"{prediction[0]}",
    )


if __name__ == "__main__":

    predict_purchase()
