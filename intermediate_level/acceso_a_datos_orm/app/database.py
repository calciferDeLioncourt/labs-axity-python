"""
Configuración de base de datos.

Este módulo contiene:
- engine SQLAlchemy,
- factory de sesiones,
- clase Base para ORM.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# URL de conexión SQLite en memoria
# DATABASE_URL = "sqlite+pysqlite:///:memory:"

# URL de conexión SQLite a archivo local
DATABASE_URL = "sqlite:///app.db"


# Engine principal de SQLAlchemy
#
# echo=True permite visualizar
# el SQL generado automáticamente.
engine = create_engine(DATABASE_URL, echo=True)


# Factory de sesiones ORM
#
# Cada sesión representa
# una unidad transaccional.
SessionLocal = sessionmaker(bind=engine)


# Clase base para modelos ORM
Base = declarative_base()
