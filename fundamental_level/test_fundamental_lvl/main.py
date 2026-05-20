import json
import logging
import time
from dataclasses import asdict, dataclass
from datetime import datetime
from functools import wraps
from pathlib import Path
from typing import Any, Callable, Generator, Protocol, TypedDict
from zoneinfo import ZoneInfo

import httpx
from pydantic import BaseModel, Field, ValidationError


# =========================================================
# 📦 TYPEDDICT
# =========================================================
class ProductPayload(TypedDict):
    id: int
    title: str
    price: float
    description: str
    category: str
    image: str


class MetricsPayload(TypedDict):
    generated_at: str
    total_products: int
    average_price: float
    images_downloaded: int


# =========================================================
# 📥 MODELO DE ENTRADA
# =========================================================


class ProductIn(BaseModel):
    """
    Modelo para validación de entrada.
    """

    id: int = Field(gt=0)
    title: str = Field(min_length=3)
    price: float = Field(gt=0)
    description: str = Field(min_length=10)
    category: str = Field(min_length=3)
    image: str = Field(min_length=5)


# =========================================================
# 📦 ENTIDAD
# =========================================================
@dataclass
class Product:
    """
    Clase de entidad para productos.
    """

    id: int
    title: str
    price: float
    description: str
    category: str
    image: str

    def print_summary(
        self,
    ) -> None:

        logger.info((f"📦 {self.title} | " f"${self.price}"))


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

DOWNLOADS_DIR = BASE_DIR / "data" / "downloads"

DOWNLOADS_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

DATA_DIR = BASE_DIR / "data"

PRODUCTS_FILE = DATA_DIR / "products.json"

METRICS_FILE = DATA_DIR / "metrics.json"


# =========================================================
# 🌐 CONFIGURACIÓN HTTP
# =========================================================

BASE_URL = "https://fakestoreapi.com/products"

TIMEOUT = 5.0

RETRY_ATTEMPTS = 3

RETRY_DELAY = 2

# =========================================================
# 🚫 EXCEPCIÓN NO RECUPERABLE
# =========================================================


class NonRetryableError(Exception):
    """
    Error que no debe reintentarse.
    """


# =========================================================
# 🔁 DECORADOR RETRY
# =========================================================


def retry(
    attempts: int,
    delay: int,
) -> Callable:
    """
    Decorador de reintentos.
    """

    def decorator(
        func: Callable,
    ) -> Callable:

        @wraps(func)
        def wrapper(
            *args: Any,
            **kwargs: Any,
        ) -> Any:

            for attempt in range(
                1,
                attempts + 1,
            ):

                try:
                    logger.info((f"🔁 Intento " f"{attempt}/{attempts}"))

                    success = func(
                        *args,
                        **kwargs,
                    )

                    if success:

                        logger.info("🎉 Operación exitosa")

                        return success

                    if attempt < attempts:

                        current_delay = delay * (2 ** (attempt - 1))

                        logger.warning(("⚠️ Reintentando " f"en {current_delay}s..."))
                        time.sleep(current_delay)

                except NonRetryableError as error:

                    logger.critical(("❌ Error no recuperable: " f"{error}"))

                    return False

            logger.critical(("❌ Operación falló " "definitivamente"))

            return False

        return wrapper

    return decorator


# =========================================================
# 📥 Consumir productos desde una API pública
# =========================================================


@retry(
    attempts=RETRY_ATTEMPTS,
    delay=RETRY_DELAY,
)
def fetch_products(
    client: httpx.Client,
    url: str = BASE_URL,
) -> list[ProductPayload] | None:
    """
    Obtiene productos desde la API.
    """

    try:
        response = client.get(
            url,
        )

        response.raise_for_status()

        products = response.json()

        logger.info((f"📦 Productos obtenidos: " f"{len(products)}"))

        return products

    except httpx.TimeoutException:

        logger.error("⏰ Timeout obteniendo productos")

        return None

    except httpx.HTTPStatusError as error:

        status_code = error.response.status_code

        logger.error(("❌ Error HTTP: " f"{status_code}"))

        if status_code == 404:

            raise NonRetryableError("Recurso no encontrado")

        return None

    except httpx.RequestError as error:

        logger.error(f"❌ Error de red: {error}")

        return None

    except OSError as error:

        logger.error(("❌ Error escribiendo archivo: " f"{error}"))

        return None


# =========================================================
# 📥 DESCARGA STREAMING
# =========================================================


@retry(
    attempts=RETRY_ATTEMPTS,
    delay=RETRY_DELAY,
)
def download_file_streaming(
    client: httpx.Client,
    url: str,
    output_path: Path,
) -> bool:
    """
    Descarga archivo por streaming.
    """

    try:

        logger.info("📥 Iniciando descarga...")

        with client.stream(
            "GET",
            url,
        ) as response:

            response.raise_for_status()

            with open(
                output_path,
                mode="wb",
            ) as file:

                for chunk in response.iter_bytes():

                    file.write(chunk)

        logger.info("✅ Descarga completada")

        return True

    except httpx.TimeoutException:

        logger.error("⏰ Timeout en descarga")

        return False

    except httpx.HTTPStatusError as error:

        status_code = error.response.status_code

        logger.error(("❌ Error HTTP: " f"{status_code}"))

        if status_code == 404:

            raise NonRetryableError("Recurso no encontrado")

        return False

    except httpx.RequestError as error:

        logger.error(f"❌ Error de red: {error}")

        return False

    except OSError as error:

        logger.error(("❌ Error escribiendo archivo: " f"{error}"))

        return False


# =========================================================
# 🌐 CREAR CLIENTE HTTP
# =========================================================


def create_http_client() -> httpx.Client:
    """
    Crea cliente HTTP configurado.
    """

    return httpx.Client(
        timeout=TIMEOUT,
        http2=True,
        follow_redirects=True,
    )


# =========================================================
# 📤 EXPORTAR JSON
# =========================================================


def export_products(
    products: list[Product],
) -> None:
    """
    Exporta productos a JSON.
    """

    try:
        serialized_products = [asdict(product) for product in products]

        with open(
            PRODUCTS_FILE,
            mode="w",
            encoding="utf-8",
        ) as file:

            json.dump(
                serialized_products,
                file,
                indent=4,
                ensure_ascii=False,
            )

        logger.info("📤 Products JSON exportado correctamente")

    except OSError as error:

        logger.error(f"❌ Error al exportar JSON: {error}")


def export_metrics(
    metrics: MetricsPayload,
) -> None:
    """
    Exporta métricas a JSON.
    """

    try:

        with open(
            METRICS_FILE,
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
# 📊 CALCULAR MÉTRICAS
# =========================================================


def calculate_metrics(
    products: list[Product],
    images_downloaded: int = 0,
) -> MetricsPayload | None:
    """
    Calcula métricas de ventas.
    """

    if not products:

        logger.warning("⚠️ No hay datos para procesar")

        return None
    total_products = len(products)

    metrics: MetricsPayload = {
        "generated_at": str(datetime.now(ZoneInfo("America/Mexico_City"))),
        "total_products": len(products),
        "average_price": sum(product.price for product in products) / total_products,
        "images_downloaded": images_downloaded,
    }

    logger.info("📊 Métricas calculadas")

    return metrics


def batch_generator(
    items: list[Product],
    batch_size: int,
) -> Generator[list[Product], None, None]:

    for index in range(
        0,
        len(items),
        batch_size,
    ):

        yield items[index : index + batch_size]


class TimerContextManager:

    def __enter__(self) -> "TimerContextManager":

        self.start_time = time.perf_counter()

        logger.info("⏱️ Timer iniciado")

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ) -> None:

        elapsed = time.perf_counter() - self.start_time

        logger.info(("⏱️ Tiempo transcurrido: " f"{elapsed:.2f}s"))


class Printable(Protocol):

    def print_summary(
        self,
    ) -> None: ...


def show_summary(
    item: Printable,
) -> None:

    item.print_summary()


def main() -> None:
    logger.info("🚀 Aplicación iniciada")

    with create_http_client() as client:
        with TimerContextManager():

            products = fetch_products(client)

            if not products:
                logger.error("❌ No se pudieron obtener productos")
                return

            try:
                validated_products = [ProductIn(**product) for product in products]
                logger.info("✅ Validación de productos exitosa")
                entities = [
                    Product(**product.model_dump()) for product in validated_products
                ]
                # for product in entities:
                #     logger.info(
                #         f"📦 Producto validado: {product.title}"
                #     )
                for batch in batch_generator(
                    entities,
                    batch_size=5,
                ):
                    logger.info(
                        f"📦 Procesando lote de productos: "
                        f"{[product.title for product in batch]}"
                    )
                    time.sleep(1)  # Simula procesamiento
                    for product in batch:
                        show_summary(product)
                        logger.info(f"✅ Producto procesado: {product.title}")

            except ValidationError as error:
                logger.error(f"❌ Error validando productos: {error}")
                return

            export_products(entities)

            downloads = 0

            for product in entities:
                logger.info(f"📥 Iniciando descarga: {product.title}")
                success = download_file_streaming(
                    client=client,
                    url=product.image,
                    output_path=DOWNLOADS_DIR / f"{product.id}.jpg",
                )
                if success:
                    downloads += 1

            metrics = calculate_metrics(entities, downloads)
            if metrics:
                export_metrics(metrics)


if __name__ == "__main__":
    main()
