from fastapi import FastAPI

from arquitectura_limpia.interfaces.api.routes.orders import router as orders_router

app = FastAPI(
    title="Orders Service",
)

app.include_router(orders_router)