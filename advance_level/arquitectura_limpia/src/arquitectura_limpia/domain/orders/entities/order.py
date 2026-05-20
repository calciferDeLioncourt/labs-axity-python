from dataclasses import dataclass
from uuid import UUID


@dataclass
class Order:
    id: UUID
    customer_name: str
    total: float