"""
Configuración centralizada de logging.

Este módulo define:
- formato de logs,
- nivel de severidad,
- instancia reutilizable de logger.
"""

import logging

# Configuración global del sistema de logs
logging.basicConfig(
    level=logging.INFO,
    format=("%(asctime)s | " "%(levelname)s | " "%(name)s | " "%(message)s"),
)

# Instancia principal de logger
logger = logging.getLogger(__name__)
