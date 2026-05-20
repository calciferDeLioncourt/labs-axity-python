"""
Tests decorator pattern.
"""

from patrones_diseno.cache.decorators import simple_cache


def test_cache_decorator() -> None:
    """
    Debe reutilizar resultado.
    """

    call_counter = {
        "count": 0,
    }

    @simple_cache
    def expensive_operation(
        value: int,
    ) -> int:

        call_counter["count"] += 1

        return value * 2

    result_1 = expensive_operation(10)

    result_2 = expensive_operation(10)

    assert result_1 == 20

    assert result_2 == 20

    # Debe ejecutarse solo una vez
    assert call_counter["count"] == 1
