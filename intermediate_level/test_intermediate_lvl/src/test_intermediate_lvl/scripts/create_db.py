from test_intermediate_lvl.infrastructure.database.base import Base

# IMPORTANTE
# cargar models
from test_intermediate_lvl.infrastructure.database.models import (  # noqa: F401
    OrderItemModel,
    OrderModel,
)
from test_intermediate_lvl.infrastructure.database.session import engine

print(
    "Creating database...",
)

Base.metadata.create_all(
    bind=engine,
)

print(
    "Database created successfully.",
)
