"""
Cache decorators.
"""

from collections.abc import Callable
from functools import wraps


def simple_cache(
    func: Callable,
) -> Callable:
    """
    Decorador caché simple.
    """

    cache: dict = {}

    @wraps(func)
    def wrapper(*args, **kwargs):

        key = str(args) + str(kwargs)

        if key in cache:

            print(
                "Retornando desde caché",
            )

            return cache[key]

        print(
            "Calculando resultado",
        )

        result = func(
            *args,
            **kwargs,
        )

        cache[key] = result

        return result

    return wrapper
