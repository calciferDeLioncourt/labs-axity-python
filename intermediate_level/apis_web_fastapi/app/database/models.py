"""
Modelos ORM.
"""

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base


class Order(Base):
    """
    Entidad orden.
    """

    __tablename__ = "orders"

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    # Nombre cliente
    customer_name: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    # Relación items
    items: Mapped[list["OrderItem"]] = relationship(
        back_populates="order",
        cascade="all, delete-orphan",
    )


class OrderItem(Base):
    """
    Entidad item de orden.
    """

    __tablename__ = "order_items"

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    # Nombre producto
    product_name: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    # Cantidad
    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    # Foreign key
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id"),
    )

    # Relación orden
    order: Mapped["Order"] = relationship(
        back_populates="items",
    )
