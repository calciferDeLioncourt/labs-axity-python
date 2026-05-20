"""
Punto principal de ejecución.

Este módulo implementa:
- creación de tablas,
- operaciones CRUD,
- manejo transaccional,
- consultas ORM.
"""

from pydantic import ValidationError
from sqlalchemy import select

# Importaciones locales
from app.database import Base, SessionLocal, engine  # noqa: F401
from app.logger import logger
from app.models import Order, OrderItem, User
from app.schemas import OrderItemSchema, UserSchema
from app.utility import log_section


def create_data() -> None:
    """
    Inserta información inicial.
    """

    try:

        with SessionLocal() as session:

            # =========================
            # VALIDACIÓN Pydantic
            # =========================

            validated_user = UserSchema(name="Alberto")

            validated_item_1 = OrderItemSchema(product_name="Teclado", quantity=1)

            validated_item_2 = OrderItemSchema(product_name="Mouse", quantity=2)

            # =========================
            # CONVERSIÓN ORM
            # =========================

            user = User(name=validated_user.name)

            order = Order()

            item_1 = OrderItem(
                product_name=validated_item_1.product_name,
                quantity=validated_item_1.quantity,
            )

            item_2 = OrderItem(
                product_name=validated_item_2.product_name,
                quantity=validated_item_2.quantity,
            )

            # =========================
            # RELACIONES ORM
            # =========================

            order.items.extend([item_1, item_2])

            user.orders.append(order)

            # =========================
            # PERSISTENCIA
            # =========================

            session.add(user)

            session.commit()

            logger.info("Datos insertados correctamente")

    except ValidationError as error:

        logger.warning(f"Error de validación: {error}")

    except Exception:

        logger.exception("Error al crear datos")


def read_data() -> None:
    """
    Consulta usuarios y relaciones asociadas.
    """

    try:

        with SessionLocal() as session:

            # Construcción de query ORM
            stmt = select(User)

            # Ejecución de consulta
            users = session.scalars(stmt).all()

            # Recorrido de resultados
            for user in users:

                logger.info(f"Usuario encontrado: {user.name}")

                for order in user.orders:

                    logger.info(f"Orden encontrada: {order.id}")

                    for item in order.items:

                        logger.info(
                            (
                                "Producto: "
                                f"{item.product_name} | "
                                f"Cantidad: {item.quantity}"
                            )
                        )

    except Exception:

        logger.exception("Error al consultar datos")


def update_data() -> None:
    """
    Actualiza información de usuario.
    """

    try:

        with SessionLocal() as session:

            # Query filtrada
            stmt = select(User).where(User.name == "Alberto")

            # Obtener resultado único
            user = session.scalar(stmt)

            if user:

                # Modificar entidad
                user.name = "Alberto Hernández"

                # Persistir cambios
                session.commit()

                logger.info("Usuario actualizado")

    except Exception:

        logger.exception("Error al actualizar usuario")


def delete_data() -> None:
    """
    Elimina usuario y relaciones asociadas.

    Gracias al cascade ORM:
    - orders serán eliminadas,
    - order_items también.
    """

    try:

        with SessionLocal() as session:

            stmt = select(User).where(User.name == "Alberto Hernández")

            user = session.scalar(stmt)

            if user:

                # Eliminación ORM
                session.delete(user)

                # Persistir cambios
                session.commit()

                logger.info("Usuario eliminado")

    except Exception:

        logger.exception("Error al eliminar usuario")


# =========================================================
# ▶️ ENTRY POINT
# =========================================================


def main() -> None:
    """
    Flujo principal del laboratorio.
    """

    # Creación automática de tablas
    log_section("Creando tablas en la base de datos...")
    # Base.metadata.create_all(
    #     bind=engine
    # )

    # CREATE
    log_section("Creando datos...")
    create_data()

    # READ
    log_section("Realizando consulta de datos...")
    read_data()

    # UPDATE
    log_section("Actualizando datos...")
    update_data()

    # READ
    log_section("Realizando consulta de datos...")
    read_data()

    # DELETE
    log_section("Realizando eliminación de datos...")
    delete_data()

    # READ
    log_section("Realizando consulta de datos...")
    read_data()


# Punto de entrada principal
if __name__ == "__main__":
    main()
