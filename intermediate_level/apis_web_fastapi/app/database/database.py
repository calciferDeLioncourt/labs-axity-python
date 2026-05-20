"""
Configuración de base de datos.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# URL conexión SQLite
DATABASE_URL = "sqlite:///app.db"


# Engine SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True,
)


# Factory de sesiones
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine,
)


# Clase base ORM
Base = declarative_base()
