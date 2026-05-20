from typing import Literal, Protocol, TypedDict

from pydantic import BaseModel, Field, ValidationError


# =========================================================
# 📦 TYPEDDICT
# =========================================================

class ProductPayload(TypedDict):
    name: str
    price: float
    stock: int
    status: OrderStatus

class ProductData(TypedDict):
    """
    Estructura tipada para datos internos simples.
    """

    name: str
    price: float
    stock: int


# =========================================================
# 📋 LITERAL TYPES
# =========================================================

OrderStatus = Literal[
    "pending",
    "completed",
    "cancelled",
]


# =========================================================
# 🖨️ PROTOCOL
# =========================================================

class Printable(Protocol):

    def print_summary(self) -> None:
        ...


# =========================================================
# 📥 MODELO DE ENTRADA
# =========================================================

class ProductIn(BaseModel):
    """
    Modelo para validación de entrada.
    """

    name: str = Field(min_length=3)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)
    status: OrderStatus


# =========================================================
# 📦 ENTIDAD
# =========================================================

class Product:
    """
    Entidad principal del sistema.
    """

    def __init__(
        self,
        name: str,
        price: float,
        stock: int,
        status: OrderStatus,
    ) -> None:

        self.name = name
        self.price = price
        self.stock = stock
        self.status = status

    def total_value(self) -> float:
        """
        Calcula valor total del inventario.
        """

        return self.price * self.stock

    def print_summary(self) -> None:
        """
        Implementa el protocolo Printable.
        """

        print(
            f"📦 {self.name} | "
            f"Precio: ${self.price:.2f} | "
            f"Stock: {self.stock} | "
            f"Estado: {self.status}"
        )

    def apply_discount(
        self,
        discount: int | float,
    ) -> float:
        """
        Aplica descuento al producto.
        """

        percentage = float(discount)

        final_price = self.price - (
            self.price * percentage / 100
        )

        return final_price


# =========================================================
# 🔄 CONVERSIONES
# =========================================================

def build_product(
    data: ProductIn,
) -> Product:
    """
    Convierte ProductIn en Product.
    """

    return Product(
        name=data.name,
        price=data.price,
        stock=data.stock,
        status=data.status,
    )


def build_internal_data() -> ProductData:
    """
    Retorna TypedDict interno.
    """

    return {
        "name": "Keyboard",
        "price": 1500.0,
        "stock": 5,
    }


# =========================================================
# 🖨️ PROTOCOL USAGE
# =========================================================

def print_entity(
    entity: Printable,
) -> None:
    """
    Funciona con cualquier objeto
    que implemente Printable.
    """

    entity.print_summary()


# =========================================================
# 🚀 MAIN
# =========================================================

def main() -> None:

    print("\n" + "=" * 60)
    print("🧪 VALIDACIÓN CON PYDANTIC")
    print("=" * 60)

    try:

        raw_product: ProductPayload = {
            "name": "Laptop",
            "price": 25000,
            "stock": 10,
            "status": "pending",
        }

        validated_product = ProductIn(
            **raw_product,
        )

        print("✅ Validación correcta")
        print(validated_product)

    except ValidationError as error:
        print("❌ Error de validación")
        print(error)
        return

    print("\n" + "=" * 60)
    print("🏗️ CREACIÓN DE ENTIDAD")
    print("=" * 60)

    product = build_product(
        validated_product,
    )

    print_entity(product)

    print("\n" + "=" * 60)
    print("💰 CÁLCULOS")
    print("=" * 60)

    inventory_value = product.total_value()

    print(
        f"Valor total inventario: "
        f"${inventory_value:.2f}"
    )

    discounted_price = product.apply_discount(
        15,
    )

    print(
        f"Precio con descuento: "
        f"${discounted_price:.2f}"
    )

    print("\n" + "=" * 60)
    print("📦 TYPEDDICT")
    print("=" * 60)

    internal_data = build_internal_data()

    print(internal_data)

    print("\n" + "=" * 60)
    print("🧪 VALIDACIÓN FALLIDA")
    print("=" * 60)

    try:

        invalid_product = ProductIn(
            name="A",
            price=-100,
            stock=-5,
            status="invalid", # type: ignore[arg-type]
        )

        print(invalid_product)

    except ValidationError as error:
        print("❌ Errores detectados:")
        print(error)


# =========================================================
# ▶️ ENTRY POINT
# =========================================================

if __name__ == "__main__":
    main()