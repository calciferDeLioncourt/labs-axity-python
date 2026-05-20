from arquitectura_limpia.application.orders.presenters.create_order_presenter import (
    CreateOrderPresenter,
)


class JsonCreateOrderPresenter(CreateOrderPresenter):

    def present(self, order_id: str) -> dict:
        return {
            "id": order_id,
            "message": "Order created",
        }