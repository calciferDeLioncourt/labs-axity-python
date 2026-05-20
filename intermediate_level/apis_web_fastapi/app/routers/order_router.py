"""
Router relacionado con órdenes.
"""

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.dependencies.auth_dependency import get_current_user
from app.dependencies.database_dependency import get_db
from app.schemas.order_schema import (
    OrderCreateSchema,
    OrderResponseSchema,
    OrderUpdateSchema,
)
from app.services.order_service import (
    create_order,
    delete_order,
    get_order_by_id,
    get_orders,
    update_order,
)

# Router principal órdenes
router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
)


@router.post(
    "",
    response_model=OrderResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Crear orden",
)
def create_order_endpoint(
    order_data: OrderCreateSchema,
    _current_user: str = Depends(
        get_current_user
    ),  # Solo para validar autenticación, no se usa el valor # noqa: F401
    db: Session = Depends(get_db),
) -> OrderResponseSchema:
    """
    Endpoint creación orden.
    """

    return create_order(
        db=db,
        order_data=order_data,
    )


@router.get(
    "",
    response_model=list[OrderResponseSchema],
    summary="Obtener órdenes",
)
def get_orders_endpoint(
    db: Session = Depends(get_db),
    _current_user: str = Depends(
        get_current_user
    ),  # Solo para validar autenticación, no se usa el valor # noqa: F401
) -> list[OrderResponseSchema]:
    """
    Endpoint consulta órdenes.
    """

    return get_orders(db=db)


@router.get(
    "/{order_id}",
    response_model=OrderResponseSchema,
    summary="Obtener orden por ID",
)
def get_order_by_id_endpoint(
    order_id: int,
    db: Session = Depends(get_db),
    _current_user: str = Depends(
        get_current_user
    ),  # Solo para validar autenticación, no se usa el valor # noqa: F401
) -> OrderResponseSchema:
    """
    Endpoint consulta orden por ID.
    """

    return get_order_by_id(
        db=db,
        order_id=order_id,
    )


@router.put(
    "/{order_id}",
    response_model=OrderResponseSchema,
    summary="Actualizar orden",
)
def update_order_endpoint(
    order_id: int,
    order_data: OrderUpdateSchema,
    db: Session = Depends(get_db),
    _current_user: str = Depends(
        get_current_user
    ),  # Solo para validar autenticación, no se usa el valor # noqa: F401
) -> OrderResponseSchema:
    """
    Endpoint actualización orden.
    """

    return update_order(
        db=db,
        order_id=order_id,
        order_data=order_data,
    )


@router.delete(
    "/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar orden",
)
def delete_order_endpoint(
    order_id: int,
    db: Session = Depends(get_db),
    _current_user: str = Depends(
        get_current_user
    ),  # Solo para validar autenticación, no se usa el valor # noqa: F401
) -> Response:
    """
    Endpoint eliminación orden.
    """

    delete_order(
        db=db,
        order_id=order_id,
    )

    return Response(
        status_code=status.HTTP_204_NO_CONTENT,
    )
