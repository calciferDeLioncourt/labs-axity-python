"""
Punto de entrada principal de FastAPI.
"""

from fastapi import FastAPI

from app.database.database import Base, engine
from app.routers.auth_router import router as auth_router
from app.routers.health_router import router as health_router
from app.routers.order_router import router as order_router

# Crear tablas automáticamente
Base.metadata.create_all(bind=engine)

# Instancia principal FastAPI
app = FastAPI(
    title="APIs Web FastAPI",
    version="1.0.0",
    description="Laboratorio FastAPI + SQLAlchemy",
)


# Registro de routers
app.include_router(health_router)
app.include_router(order_router)
app.include_router(auth_router)
