"""
Benchmark examples.
"""

import cProfile
import pstats
import timeit

from concurrencia_rendimiento.cpu_bound import fibonacci


def benchmark_sum() -> None:
    """
    Benchmark simple.
    """

    execution_time = timeit.timeit(
        stmt="sum(range(1000))",
        number=100_000,
    )

    print(
        f"Tiempo benchmark: " f"{execution_time:.4f} segundos",
    )


def profile_fibonacci() -> None:
    """
    Perfila Fibonacci.
    """

    profiler = cProfile.Profile()

    profiler.enable()

    fibonacci(35)

    profiler.disable()

    stats = pstats.Stats(
        profiler,
    )

    stats.sort_stats(
        "cumtime",
    )

    stats.print_stats(10)


if __name__ == "__main__":

    benchmark_sum()
    profile_fibonacci()
