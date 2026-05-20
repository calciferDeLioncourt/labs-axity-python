"""
Synchronous fetcher example.
"""

import time

import httpx

URLS = [
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
]


def fetch_url(
    url: str,
) -> int:
    """
    Realiza request síncrono.
    """

    response = httpx.get(url)

    return response.status_code


def run_sync_fetcher() -> None:
    """
    Ejecuta requests secuenciales.
    """

    start = time.perf_counter()

    for url in URLS:

        status = fetch_url(url)

        print(
            f"Status: {status}",
        )

    elapsed = time.perf_counter() - start

    print(
        f"Tiempo total sync: " f"{elapsed:.2f} segundos",
    )


if __name__ == "__main__":

    run_sync_fetcher()
