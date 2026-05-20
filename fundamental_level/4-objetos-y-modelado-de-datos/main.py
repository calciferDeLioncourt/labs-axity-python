from dataclasses import dataclass, field
from typing import List

from pydantic import BaseModel, Field, ValidationError

# =========================================================
# 📦 ENTIDAD DE DOMINIO (DATACLASS)
# =========================================================


@dataclass(order=True)
class Order:
    """
    Representa una orden de compra dentro del sistema.
    """

    id: int
    customer: str
    product: str
    quantity: int
    unit_price: float

    tags: List[str] = field(default_factory=list)

    @property
    def total(self) -> float:
        """
        Calcula el total de la orden.
        """
        return self.quantity * self.unit_price

    def add_tag(self, tag: str) -> None:
        """
        Agrega una etiqueta a la orden.
        """

        if tag not in self.tags:
            self.tags.append(tag)

    def __str__(self) -> str:
        return (
            f"Order(id={self.id}, "
            f"customer='{self.customer}', "
            f"total=${self.total:.2f})"
        )


# =========================================================
# 📥 MODELO DE ENTRADA (PYDANTIC)
# =========================================================


class OrderIn(BaseModel):
    """
    Modelo para validar datos de entrada.
    """

    customer: str = Field(min_length=3)
    product: str = Field(min_length=2)
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


# =========================================================
# 📤 MODELO DE SALIDA (PYDANTIC)
# =========================================================


class OrderOut(BaseModel):
    """
    Modelo serializable para respuestas.
    """

    id: int
    customer: str
    product: str
    quantity: int
    unit_price: float
    total: float
    tags: List[str]


# =========================================================
# 🔄 CONVERSIÓN ENTRE MODELOS
# =========================================================


def build_order(order_id: int, data: OrderIn) -> Order:
    """
    Convierte un modelo Pydantic en una entidad Order.
    """

    return Order(
        id=order_id,
        customer=data.customer,
        product=data.product,
        quantity=data.quantity,
        unit_price=data.unit_price,
    )


def serialize_order(order: Order) -> OrderOut:
    """
    Convierte una entidad Order en un modelo de salida.
    """

    return OrderOut(
        id=order.id,
        customer=order.customer,
        product=order.product,
        quantity=order.quantity,
        unit_price=order.unit_price,
        total=order.total,
        tags=order.tags,
    )


# =========================================================
# 📊 UTILIDADES
# =========================================================


def print_separator():
    print("\n" + "=" * 60 + "\n")


# =========================================================
# 🚀 MAIN
# =========================================================


def main():

    print_separator()
    print("🧪 VALIDACIÓN CON PYDANTIC")
    print_separator()

    try:

        raw_order = {
            "customer": "Alberto",
            "product": "Laptop",
            "quantity": 2,
            "unit_price": 1500.50,
        }

        validated_order = OrderIn(**raw_order)

        print("✅ Datos validados correctamente")
        print(validated_order)

    except ValidationError as error:
        print("❌ Error de validación")
        print(error)
        return

    print_separator()
    print("🏗️ CREACIÓN DE ENTIDAD")
    print_separator()

    order = build_order(
        order_id=1,
        data=validated_order,
    )

    print(order)

    print_separator()
    print("🏷️ AGREGANDO ETIQUETAS")
    print_separator()

    order.add_tag("priority")
    order.add_tag("tech")
    order.add_tag("priority")

    print(order.tags)

    print_separator()
    print("💰 CÁLCULO DERIVADO")
    print_separator()

    print(f"Total calculado: ${order.total:.2f}")

    print_separator()
    print("⚖️ COMPARACIONES")
    print_separator()

    another_order = Order(
        id=2,
        customer="Ana",
        product="Mouse",
        quantity=1,
        unit_price=50,
    )

    print(f"¿Order 1 > Order 2?: {order > another_order}")

    print_separator()
    print("📤 SERIALIZACIÓN")
    print_separator()

    serialized = serialize_order(order)

    print(serialized.model_dump())

    print_separator()
    print("🧪 VALIDACIÓN FALLIDA")
    print_separator()

    try:

        invalid_order = OrderIn(
            customer="A",
            product="",
            quantity=-5,
            unit_price=-100,
        )

        print(invalid_order)

    except ValidationError as error:
        print("❌ Se detectaron errores:")
        print(error)


# =========================================================
# ▶️ ENTRY POINT
# =========================================================

if __name__ == "__main__":
    main()
