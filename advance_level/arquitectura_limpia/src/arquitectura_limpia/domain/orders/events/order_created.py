from dataclasses import dataclass
from uuid import UUID


@dataclass
class OrderCreated:
    order_id: UUID