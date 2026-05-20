"""
Train ML model.
"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

# =========================================================
# 📁 PATHS
# =========================================================

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
CSV_FILE = DATA_DIR / "customers.csv"
JOBLIB_FILE = BASE_DIR / "models" / "classifier.joblib"


def load_data() -> pd.DataFrame | None:
    """
    Carga dataset.
    """

    if not CSV_FILE.exists():
        print("⚠️ CSV no encontrado", CSV_FILE)
        return None

    return pd.read_csv(
        CSV_FILE,
    )


def prepare_data(
    dataframe: pd.DataFrame,
):
    """
    Prepara features y target.
    """

    x = dataframe[["age", "salary"]]

    y = dataframe["purchased"]

    return x, y


def split_dataset(
    x,
    y,
):
    """
    Divide dataset.
    """

    return train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
    )


def train_model(
    x_train,
    y_train,
) -> LogisticRegression:
    """
    Entrena clasificador.
    """

    model = LogisticRegression()

    model.fit(
        x_train,
        y_train,
    )

    return model


def evaluate_model(
    model: LogisticRegression,
    x_test,
    y_test,
) -> None:
    """
    Evalúa modelo.
    """

    predictions = model.predict(
        x_test,
    )

    accuracy = accuracy_score(
        y_test,
        predictions,
    )

    print(
        f"Accuracy: " f"{accuracy:.2f}",
    )


def save_model(
    model: LogisticRegression,
) -> None:
    """
    Serializa modelo.
    """

    joblib.dump(
        model,
        JOBLIB_FILE,
    )

    print(
        "Modelo guardado",
    )


def main() -> None:
    """
    Ejecuta entrenamiento.
    """

    dataframe = load_data()

    if dataframe is None:
        print("⚠️ No se pudo cargar el dataset")
        return

    x, y = prepare_data(
        dataframe,
    )

    (
        x_train,
        x_test,
        y_train,
        y_test,
    ) = split_dataset(x, y)

    model = train_model(
        x_train,
        y_train,
    )

    evaluate_model(
        model,
        x_test,
        y_test,
    )

    save_model(model)


if __name__ == "__main__":

    main()
