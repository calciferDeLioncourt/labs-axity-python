import logging
import time
from collections.abc import Callable
from functools import wraps
from pathlib import Path
from typing import Any

import httpx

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

DOWNLOADS_DIR = BASE_DIR / "downloads"

DOWNLOADS_DIR.mkdir(
    exist_ok=True,
)

OUTPUT_FILE = DOWNLOADS_DIR / "sample_image.jpg"


# =========================================================
# 🌐 CONFIGURACIÓN HTTP
# =========================================================

BASE_URL = "https://picsum.photos/1200/800/gato"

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

            total_size = int(
                response.headers.get(
                    "Content-Length",
                    0,
                )
            )

            downloaded = 0

            with open(
                output_path,
                mode="wb",
            ) as file:

                for chunk in response.iter_bytes():

                    file.write(chunk)

                    downloaded += len(chunk)

                    logger.info(
                        ("⬇️ Descargados " f"{downloaded} bytes " f"de {total_size}")
                    )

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
# 📄 MOSTRAR INFO ARCHIVO
# =========================================================


def show_download_info(
    path: Path,
) -> None:
    """
    Muestra información del archivo.
    """

    if not path.exists():

        logger.error("❌ Archivo no encontrado")

        return

    size = path.stat().st_size

    logger.info((f"📄 Archivo descargado: " f"{path.name}"))

    logger.info(f"📦 Tamaño: {size} bytes")


# =========================================================
# 🚀 MAIN
# =========================================================


def main() -> None:

    logger.info("🚀 Aplicación iniciada")

    client = create_http_client()

    success = download_file_streaming(
        client,
        BASE_URL,
        OUTPUT_FILE,
    )

    client.close()

    if success:

        show_download_info(OUTPUT_FILE)

    else:

        logger.error("❌ No fue posible descargar")

    logger.info("🏁 Aplicación finalizada")


# =========================================================
# ▶️ ENTRY POINT
# =========================================================

if __name__ == "__main__":
    main()
