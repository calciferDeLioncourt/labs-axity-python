from pydantic import BaseModel


class CreateOrderRequest(BaseModel):
    customer_name: str
    total: float