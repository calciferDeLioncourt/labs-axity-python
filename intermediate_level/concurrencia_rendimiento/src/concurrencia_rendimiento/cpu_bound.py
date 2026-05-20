"""
CPU-bound example.
"""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def fibonacci(
    n: int,
) -> int:
    """
    Fibonacci recursivo.
    """

    if n <= 1:

        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


def run_sequential() -> None:
    """
    Ejecución secuencial.
    """

    start = time.perf_counter()

    results = [
        fibonacci(35),
        fibonacci(35),
        fibonacci(35),
        fibonacci(35),
    ]

    elapsed = time.perf_counter() - start

    print(
        f"Resultados: {results}",
    )

    print(
        f"Tiempo secuencial: " f"{elapsed:.2f} segundos",
    )


def run_threads() -> None:
    """
    Ejecución con threads.
    """

    start = time.perf_counter()

    with ThreadPoolExecutor(
        max_workers=4,
    ) as executor:

        results = list(
            executor.map(
                fibonacci,
                [35, 35, 35, 35],
            )
        )

    elapsed = time.perf_counter() - start

    print(
        f"Resultados threads: " f"{results}",
    )

    print(
        f"Tiempo threads: " f"{elapsed:.2f} segundos",
    )


def run_processes() -> None:
    """
    Ejecución con procesos.
    """

    start = time.perf_counter()

    with ProcessPoolExecutor(
        max_workers=4,
    ) as executor:

        results = list(
            executor.map(
                fibonacci,
                [35, 35, 35, 35],
            )
        )

    elapsed = time.perf_counter() - start

    print(
        f"Resultados processes: " f"{results}",
    )

    print(
        f"Tiempo processes: " f"{elapsed:.2f} segundos",
    )


if __name__ == "__main__":

    run_sequential()
    run_threads()
    run_processes()
