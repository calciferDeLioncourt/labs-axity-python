# Instancia principal FastAPI
from fastapi import FastAPI

from test_intermediate_lvl.api.routers.auth_router import router as auth_router
from test_intermediate_lvl.api.routers.health_router import (
    router as health_router,
)
from test_intermediate_lvl.api.routers.orders_router import (
    router as orders_router,
)

app = FastAPI(
    title="APIs Web FastAPI",
    version="1.0.0",
    description="Test Intermediate Level API",
)

# Registro de routers
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(orders_router)
