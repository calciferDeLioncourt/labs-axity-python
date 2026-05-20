"""
Módulo de ejemplo para demostrar:
- Cumplimiento de PEP 8
- Uso de tipado
- Manejo de excepciones de lint documentadas
"""

# Ejemplo educativo: mantenemos imports no usados para demostrar cómo ignorar reglas de lint
import os  # noqa: F401
import sys  # noqa: F401

# Ejemplo educativo: esta variable no se usa intencionalmente para demostrar cómo ignorar reglas de lint (F841)
unused_value = 123  # noqa: F841


def suma(a: int, b: int) -> int:
    """Suma dos números enteros."""
    return a + b


if __name__ == "__main__":
    resultado = suma(1, 2)
    print(f"Resultado: {resultado}")
