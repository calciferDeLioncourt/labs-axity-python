import asyncio

from arquitectura_limpia.infrastructure.database.base import Base
from arquitectura_limpia.infrastructure.database.session import engine

# IMPORTANTE:
# importar modelos para registrar metadata
from arquitectura_limpia.infrastructure.database.models.order_model import (
    OrderModel,
)


async def create_db():

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    print("Database tables created successfully")


if __name__ == "__main__":
    asyncio.run(create_db())