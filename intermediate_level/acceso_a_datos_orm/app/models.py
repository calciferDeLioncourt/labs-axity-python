"""
Definición de entidades ORM.

Este módulo contiene:
- modelos,
- relaciones,
- foreign keys,
- mapeo ORM ↔ tablas SQL.
"""

from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class User(Base):
    """
    Entidad usuario.

    Representa la tabla users.
    """

    __tablename__ = "users"

    # Primary key
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Nombre del usuario
    name: Mapped[str] = mapped_column(String)

    # Email del usuario
    email: Mapped[str] = mapped_column(String, unique=True)

    # Relación 1:N
    #
    # Un usuario puede tener múltiples órdenes.
    #
    # cascade permite eliminar automáticamente
    # entidades hijas relacionadas.
    orders: Mapped[list["Order"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class Order(Base):
    """
    Entidad orden.

    Representa órdenes realizadas por usuarios.
    """

    __tablename__ = "orders"

    # Primary key
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Foreign key hacia users.id
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    # Relación N:1
    #
    # Muchas órdenes pertenecen
    # a un usuario.
    user: Mapped["User"] = relationship(back_populates="orders")

    # Relación 1:N
    #
    # Una orden contiene múltiples items.
    items: Mapped[list["OrderItem"]] = relationship(
        back_populates="order", cascade="all, delete-orphan"
    )


class OrderItem(Base):
    """
    Entidad item de orden.

    Representa productos asociados
    a una orden.
    """

    __tablename__ = "order_items"

    # Primary key
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # Nombre del producto
    product_name: Mapped[str] = mapped_column(String)

    # Cantidad solicitada
    quantity: Mapped[int] = mapped_column(Integer)

    # Foreign key hacia orders.id
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"))

    # Relación N:1
    #
    # Muchos items pertenecen
    # a una orden.
    order: Mapped["Order"] = relationship(back_populates="items")
