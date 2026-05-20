"""
Async fetcher example.
"""

import asyncio
import time

import httpx

URLS = [
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
]


async def fetch_url(
    client: httpx.AsyncClient,
    url: str,
) -> int:
    """
    Realiza request async.
    """

    response = await client.get(url)

    return response.status_code


async def run_async_fetcher() -> None:
    """
    Ejecuta requests concurrentes.
    """

    start = time.perf_counter()

    async with httpx.AsyncClient() as client:

        tasks = [fetch_url(client, url) for url in URLS]

        results = await asyncio.gather(
            *tasks,
        )

    for status in results:

        print(
            f"Status: {status}",
        )

    elapsed = time.perf_counter() - start

    print(
        f"Tiempo total async: " f"{elapsed:.2f} segundos",
    )


if __name__ == "__main__":

    asyncio.run(
        run_async_fetcher(),
    )
