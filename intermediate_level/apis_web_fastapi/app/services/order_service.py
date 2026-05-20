"""
Servicios relacionados con órdenes.
"""

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.logger import logger
from app.database.models import Order, OrderItem
from app.schemas.order_schema import OrderCreateSchema, OrderUpdateSchema


def create_order(
    db: Session,
    order_data: OrderCreateSchema,
) -> Order:
    """
    Crea una nueva orden.
    """

    try:

        # Crear entidad orden
        order = Order(
            customer_name=order_data.customer_name,
        )

        # Crear items asociados
        order.items = [
            OrderItem(
                product_name=item.product_name,
                quantity=item.quantity,
            )
            for item in order_data.items
        ]

        # Persistir orden
        db.add(order)

        db.commit()

        db.refresh(order)

        logger.info(
            "Orden creada correctamente",
        )

        return order

    except Exception:

        db.rollback()

        logger.exception(
            "Error al crear orden",
        )

        raise


def get_orders(
    db: Session,
) -> list[Order]:
    """
    Obtiene todas las órdenes.
    """

    try:

        orders = db.query(Order).all()

        logger.info(
            "Consulta de órdenes realizada",
        )

        return orders

    except Exception:

        logger.exception(
            "Error al consultar órdenes",
        )

        raise


def get_order_by_id(
    db: Session,
    order_id: int,
) -> Order:
    """
    Obtiene orden por ID.
    """

    try:

        order = db.query(Order).filter(Order.id == order_id).first()

        if order is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Orden no encontrada",
            )

        logger.info(
            "Orden encontrada",
        )

        return order

    except HTTPException:
        logger.exception(
            "Orden no encontrada",
        )

        raise

    except Exception:

        logger.exception(
            "Error al consultar orden",
        )

        raise


def update_order(
    db: Session,
    order_id: int,
    order_data: OrderUpdateSchema,
) -> Order:
    """
    Actualiza orden.
    """

    try:

        order = db.query(Order).filter(Order.id == order_id).first()

        if order is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Orden no encontrada",
            )

        order.customer_name = order_data.customer_name

        db.commit()

        db.refresh(order)

        logger.info(
            "Orden actualizada",
        )

        return order

    except HTTPException:

        raise

    except Exception:

        db.rollback()

        logger.exception(
            "Error al actualizar orden",
        )

        raise


def delete_order(
    db: Session,
    order_id: int,
) -> None:
    """
    Elimina orden.
    """

    try:

        order = db.query(Order).filter(Order.id == order_id).first()

        if order is None:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Orden no encontrada",
            )

        db.delete(order)

        db.commit()

        logger.info(
            "Orden eliminada",
        )

    except HTTPException:

        raise

    except Exception:

        db.rollback()

        logger.exception(
            "Error al eliminar orden",
        )

        raise
