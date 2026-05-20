from abc import ABC, abstractmethod


class CreateOrderPresenter(ABC):

    @abstractmethod
    def present(self, order_id: str) -> dict:
        pass