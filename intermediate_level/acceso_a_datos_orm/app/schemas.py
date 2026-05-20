"""
Schemas de validación.

Pydantic valida datos de entrada
antes de persistirlos.
"""

from pydantic import BaseModel, Field


class OrderItemSchema(BaseModel):

    product_name: str = Field(min_length=3, max_length=50)

    quantity: int = Field(gt=0)


class UserSchema(BaseModel):

    name: str = Field(min_length=3, max_length=50)
