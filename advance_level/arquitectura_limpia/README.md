# Laboratorio: Reestructuración de Orders a Arquitectura Limpia

## Introducción

Este laboratorio tuvo como objetivo transformar un servicio tradicional de manejo de órdenes hacia una arquitectura basada en principios de Clean Architecture, separando claramente las responsabilidades entre dominio, aplicación, infraestructura e interfaces.

Además de la separación de capas, se incorporaron conceptos avanzados como:

- Unit of Work
- Eventos de dominio
- Presenters
- Repositorios abstractos
- Casos de uso desacoplados

El resultado final es un servicio más mantenible, escalable y testeable.

---

# Objetivos del laboratorio

## Objetivo 1
### Estructurar un servicio con capas independientes y reglas claras

Se implementó una arquitectura por capas con separación explícita de responsabilidades:

```text
domain/
application/
infrastructure/
interfaces/
```

### Cómo se cumplió

- El dominio contiene entidades y contratos abstractos.
- La aplicación contiene los casos de uso.
- La infraestructura implementa persistencia y acceso a base de datos.
- Las interfaces exponen la API mediante FastAPI.

Esto permite que la lógica de negocio no dependa directamente de frameworks, bases de datos o librerías externas.

---

## Objetivo 2
### Gestionar transacciones y publicar eventos

Se implementó el patrón Unit of Work para centralizar el manejo transaccional.

También se agregó un sistema de eventos de dominio mediante:

- EventBus
- OrderCreated
- OrderCreatedHandler

### Cómo se cumplió

El caso de uso:

1. Guarda la orden.
2. Realiza commit mediante UnitOfWork.
3. Publica el evento OrderCreated.
4. El handler procesa el evento de forma desacoplada.

Esto evita acoplar lógica secundaria directamente al caso de uso.

---

# Componentes implementados

## Entidad de dominio

La entidad `Order` representa el núcleo del dominio y no depende de SQLAlchemy ni FastAPI.

Responsabilidades:
- Representar una orden
- Encapsular información de negocio

---

## Repository Pattern

Se definió un contrato abstracto:

```python
OrderRepository
```

Y una implementación concreta:

```python
SqlAlchemyOrderRepository
```

Beneficios:
- Desacoplamiento de persistencia
- Facilidad para testing
- Reemplazo sencillo de infraestructura

---

## Presenter

Se implementó:

```python
CreateOrderPresenter
```

y:

```python
JsonCreateOrderPresenter
```

El presenter evita que el caso de uso conozca detalles de FastAPI o respuestas HTTP.

---

## Unit of Work

Se creó:

```python
UnitOfWork
SqlAlchemyUnitOfWork
```

Responsabilidades:
- Commit
- Rollback
- Control transaccional

Esto centraliza el manejo de transacciones y evita commits dispersos.

---

## Eventos de dominio

Evento implementado:

```python
OrderCreated
```

Handler implementado:

```python
OrderCreatedHandler
```

Esto permite extender comportamiento sin modificar directamente el caso de uso.

---

# Arquitectura final

```text
src/
└── arquitectura_limpia/
    ├── application/
    ├── domain/
    ├── infrastructure/
    ├── interfaces/
    └── main.py
```

---

# Flujo de ejecución

1. FastAPI recibe request.
2. El controller crea dependencias.
3. Se ejecuta el caso de uso.
4. El repositorio guarda la entidad.
5. UnitOfWork realiza commit.
6. EventBus publica el evento.
7. Presenter genera la respuesta.

---

# Configuración de base de datos

Para simplificar el laboratorio se utilizó SQLite async.

URL utilizada:

```python
DATABASE_URL = "sqlite+aiosqlite:///./orders.db"
```

---

# Script independiente para crear base de datos

Se implementó un script independiente:

```text
create_db.py
```

Responsabilidades:
- Crear tablas
- Inicializar metadata
- Separar bootstrap de infraestructura del arranque de la API

---

# Comandos utilizados

## Instalar dependencias

```bash
poetry add fastapi uvicorn sqlalchemy aiosqlite pydantic
```

---

## Crear base de datos

```bash
poetry run python src/arquitectura_limpia/infrastructure/database/scripts/create_db.py
```

---

## Ejecutar API

```bash
poetry run uvicorn src.arquitectura_limpia.main:app --reload
```

---

# Endpoint disponible

## Crear orden

```http
POST /orders
```

### Request

```json
{
  "customer_name": "alberto",
  "total": 1
}
```

### Response esperada

```json
{
  "id": "uuid",
  "message": "Order created"
}
```