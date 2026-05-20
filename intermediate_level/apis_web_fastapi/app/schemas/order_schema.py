"""
Schemas relacionados con órdenes.
"""

from pydantic import BaseModel, Field


class OrderItemCreateSchema(BaseModel):
    """
    Schema creación item.
    """

    product_name: str = Field(
        min_length=3,
        max_length=100,
    )

    quantity: int = Field(
        gt=0,
    )


class OrderCreateSchema(BaseModel):
    """
    Schema creación orden.
    """

    customer_name: str = Field(
        min_length=3,
        max_length=100,
    )

    items: list[OrderItemCreateSchema] = Field(
        min_length=1,
    )


class OrderItemResponseSchema(BaseModel):
    """
    Schema respuesta item.
    """

    id: int
    product_name: str
    quantity: int

    model_config = {
        "from_attributes": True,
    }


class OrderResponseSchema(BaseModel):
    """
    Schema respuesta orden.
    """

    id: int
    customer_name: str
    items: list[OrderItemResponseSchema]

    model_config = {
        "from_attributes": True,
    }


class OrderUpdateSchema(BaseModel):
    """
    Schema actualización orden.
    """

    customer_name: str = Field(
        min_length=3,
        max_length=100,
    )
