"""
Data preprocessing.
"""

from pathlib import Path

import pandas as pd

# =========================================================
# 📁 PATHS
# =========================================================

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
CSV_FILE = DATA_DIR / "customers.csv"


def load_data() -> pd.DataFrame | None:
    """
    Carga dataset CSV.
    """
    if not CSV_FILE.exists():

        print("⚠️ CSV no encontrado", CSV_FILE)

        return None

    dataframe = pd.read_csv(
        CSV_FILE,
    )

    return dataframe


def main() -> None:
    """
    Ejecuta preprocessing.
    """

    dataframe = load_data()

    if dataframe is None:
        print("⚠️ No se pudo cargar el dataset")
        return

    print(dataframe.head())

    print()

    print(dataframe.info())

    print()

    print(dataframe.describe())


if __name__ == "__main__":

    main()
