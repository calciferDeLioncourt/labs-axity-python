# =========================================================
# 📊 UTILIDADES
# =========================================================


from venv import logger


def print_separator():
    print("\n" + "=" * 60 + "\n")


def log_section(title: str) -> None:
    """Función para imprimir un título de sección con formato."""
    print_separator()
    logger.info(f"📌 {title}")
    print_separator()
