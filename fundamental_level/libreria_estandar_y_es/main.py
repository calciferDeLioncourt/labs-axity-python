import csv
import json
import logging
from datetime import datetime
from pathlib import Path
from statistics import mean
from zoneinfo import ZoneInfo

# =========================================================
# ⚙️ CONFIGURACIÓN DE LOGGING
# =========================================================

logging.basicConfig(
    level=logging.INFO,
    format=("%(asctime)s | " "%(levelname)s | " "%(message)s"),
)

logger = logging.getLogger(__name__)


# =========================================================
# 📁 PATHS
# =========================================================

BASE_DIR = Path(__file__).parent

DATA_DIR = BASE_DIR / "data"

CSV_FILE = DATA_DIR / "sales.csv"

OUTPUT_FILE = DATA_DIR / "metrics.json"


# =========================================================
# 📦 CREAR DIRECTORIO
# =========================================================


def ensure_data_directory() -> None:
    """
    Crea el directorio data si no existe.
    """

    DATA_DIR.mkdir(exist_ok=True)

    logger.info("📁 Directorio data verificado")


# =========================================================
# 📝 CREAR CSV DE EJEMPLO
# =========================================================


def create_sample_csv(
    overwrite: bool = False,
) -> None:
    """
    Crea un CSV de ejemplo. Si no existe, lo genera con datos de ventas simulados.
    """

    if CSV_FILE.exists() and not overwrite:

        logger.warning("⚠️ CSV ya existe")

        return

    rows = [
        {
            "product": "Laptop",
            "quantity": 2,
            "price": 25000,
        },
        {
            "product": "Mouse",
            "quantity": 5,
            "price": 500,
        },
        {
            "product": "Keyboard",
            "quantity": 3,
            "price": 1200,
        },
        {
            "product": "Monitor",
            "quantity": 1,
            "price": 7000,
        },
    ]

    with open(
        CSV_FILE,
        mode="w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "product",
                "quantity",
                "price",
            ],
        )

        writer.writeheader()

        writer.writerows(rows)

    logger.info("📝 CSV de ejemplo creado")


# =========================================================
# 📥 LEER CSV
# =========================================================


def load_sales_data() -> list[dict]:
    """
    Lee datos del CSV.
    """

    sales: list[dict] = []

    try:

        with open(
            CSV_FILE,
            mode="r",
            encoding="utf-8",
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                sales.append(
                    {
                        "product": row["product"],
                        "quantity": int(row["quantity"]),
                        "price": float(row["price"]),
                    }
                )

        logger.info("📥 Datos cargados correctamente")

        return sales

    except FileNotFoundError:

        logger.error("❌ Archivo CSV no encontrado")

        return []

    except ValueError as error:

        logger.warning(f"⚠️ Error de conversión: {error}")

        return []


# =========================================================
# 📊 CALCULAR MÉTRICAS
# =========================================================


def calculate_metrics(
    sales: list[dict],
) -> dict:
    """
    Calcula métricas de ventas.
    """

    if not sales:

        logger.warning("⚠️ No hay datos para procesar")

        return {}

    totals = []

    total_products = 0

    for sale in sales:

        sale_total = sale["quantity"] * sale["price"]

        totals.append(sale_total)

        total_products += sale["quantity"]

    metrics = {
        "generated_at": str(datetime.now(ZoneInfo("America/Mexico_City"))),
        "total_sales": round(
            sum(totals),
            2,
        ),
        "average_sale": round(
            mean(totals),
            2,
        ),
        "total_products_sold": total_products,
        "transactions": len(sales),
    }

    logger.info("📊 Métricas calculadas")

    return metrics


# =========================================================
# 📤 EXPORTAR JSON
# =========================================================


def export_metrics(
    metrics: dict,
) -> None:
    """
    Exporta métricas a JSON.
    """

    try:

        with open(
            OUTPUT_FILE,
            mode="w",
            encoding="utf-8",
        ) as file:

            json.dump(
                metrics,
                file,
                indent=4,
                ensure_ascii=False,
            )

        logger.info("📤 JSON exportado correctamente")

    except OSError as error:

        logger.error(f"❌ Error al exportar JSON: {error}")


# =========================================================
# 📄 MOSTRAR JSON
# =========================================================


def show_exported_json() -> None:
    """
    Muestra contenido JSON exportado.
    """

    try:

        content = OUTPUT_FILE.read_text(
            encoding="utf-8",
        )

        print("\n📄 JSON generado:\n")

        print(content)

    except FileNotFoundError:

        logger.error("❌ JSON no encontrado")


# =========================================================
# 🚀 MAIN
# =========================================================


def main() -> None:

    logger.info("🚀 Aplicación iniciada")

    ensure_data_directory()

    create_sample_csv(False)

    sales = load_sales_data()

    metrics = calculate_metrics(sales)

    export_metrics(metrics)

    show_exported_json()

    logger.info("✅ Proceso finalizado")


# =========================================================
# ▶️ ENTRY POINT
# =========================================================

if __name__ == "__main__":
    main()
