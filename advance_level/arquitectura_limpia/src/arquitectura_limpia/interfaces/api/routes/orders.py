from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from arquitectura_limpia.application.common.events.event_bus import EventBus
from arquitectura_limpia.application.orders.event_handlers.order_crated_handler import OrderCreatedHandler
from arquitectura_limpia.application.orders.use_case.create_order import CreateOrderUseCase
from arquitectura_limpia.domain.orders.events.order_created import OrderCreated
from arquitectura_limpia.infrastructure.database.repositories.sqlalchemy_order_repository import SqlAlchemyOrderRepository
from arquitectura_limpia.infrastructure.database.unit_of_work.sqlalchemy_uow import SqlAlchemyUnitOfWork
from arquitectura_limpia.interfaces.api.dependencies import get_session
from arquitectura_limpia.interfaces.api.presenters.json_create_order_presenter import JsonCreateOrderPresenter
from arquitectura_limpia.interfaces.api.presenters.json_create_order_presenter import (
    JsonCreateOrderPresenter,
)
from arquitectura_limpia.interfaces.api.schemas.create_order_request import (
    CreateOrderRequest,
)

router = APIRouter()

@router.post("/orders")
async def create_order(
    request: CreateOrderRequest,
    session: AsyncSession = Depends(get_session),
):

    repository = SqlAlchemyOrderRepository(session)

    presenter = JsonCreateOrderPresenter()

    uow = SqlAlchemyUnitOfWork(session)

    event_bus = EventBus()

    event_bus.subscribe(
        OrderCreated,
        OrderCreatedHandler(),
    )

    use_case = CreateOrderUseCase(
        repository=repository,
        presenter=presenter,
        unit_of_work=uow,
        event_bus=event_bus,
    )

    return await use_case.execute(
        customer_name=request.customer_name,
        total=request.total,
    )