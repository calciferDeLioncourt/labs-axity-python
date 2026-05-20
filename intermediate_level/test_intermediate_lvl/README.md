# Laboratorio Integrador — Backend Python Profesional

## Objetivo General

Construir un sistema backend completo que integre TODOS los conceptos aprendidos hasta ahora:

- FastAPI
- SQLAlchemy
- Testing y TDD
- Concurrencia y rendimiento
- SOLID
- Patrones de diseño
- Ciencia de datos
- Arquitectura Hexagonal
- Dependency Injection
- AsyncIO
- Protocols
- Contract Testing

---

# Contexto del Proyecto

Construirás un:

# Sistema Inteligente de Gestión de Órdenes

El sistema permitirá:

- crear órdenes,
- calcular precios dinámicamente,
- persistir datos,
- notificar usuarios,
- ejecutar inferencia ML,
- manejar concurrencia,
- desacoplar infraestructura,
- aplicar arquitectura hexagonal.

---

# Objetivo Arquitectónico

La solución debe aproximarse a una arquitectura profesional real.

---

# Arquitectura objetivo

```text
src/
└── test_intermediate_lvl/
    ├── domain/
    │   ├── entities/
    │   ├── value_objects/
    │   └── ports/
    │
    ├── application/
    │   ├── dtos/
    │   ├── services/
    │   └── use_cases/
    │
    ├── infrastructure/
    │   ├── database/
    │   ├── repositories/
    │   ├── notifications/
    │   ├── cache/
    │   └── ml/
    │
    ├── api/
    │   ├── routers/
    │   ├── dependencies/
    │   └── main.py
    │
    ├── providers/
    ├── tests/
    └── scripts/
```

---

# Requerimientos Funcionales

## 1. Gestión de órdenes

Implementar:

- crear orden,
- listar órdenes,
- obtener orden por id.

---

## 2. Pricing dinámico (Strategy Pattern)

El sistema debe soportar múltiples estrategias:

| Estrategia    | Comportamiento    |
|---            |---                |
| Regular       | Precio normal     |
| VIP           | 20% descuento     |
| Employee      | 50% descuento     |
| BlackFriday   | 70% descuento     |

La estrategia debe inyectarse dinámicamente.

---

## 3. Persistencia desacoplada

Implementar puerto:

```python
OrderRepositoryPort
```

Implementaciones:

- MemoryOrderRepository
- SQLAlchemyOrderRepository

---

## 4. Notificaciones (Adapter Pattern)

Implementar:

```python
NotificationPort
```

Adaptadores:

- HTTPNotificationAdapter
- ConsoleNotificationAdapter

---

## 5. Caché (Decorator Pattern)

Agregar caché para:

```python
get_order_by_id()
```

Requisitos:

- evitar recalcular consultas repetidas,
- mostrar logs cache hit/miss,
- utilizar decorator personalizado.

---

## 6. Machine Learning

Entrenar modelo ML que prediga:

```text
probabilidad de compra premium
```

Dataset ejemplo:

| age   | salary    | premium   |
|---    |---        |---        |
| 22    | 25000     | 0         |
| 45    | 85000     | 1         |

---

## 7. Inferencia ML

Crear endpoint:

```text
POST /predict-premium
```

que:

- cargue modelo serializado,
- ejecute inferencia,
- retorne predicción.

---

## 8. AsyncIO y rendimiento

Implementar:

```python
async notification dispatcher
```

Características:

- múltiples notificaciones concurrentes,
- semáforo,
- httpx.AsyncClient.

---

## 9. Background tasks

La creación de órdenes debe:

- responder inmediatamente,
- enviar notificaciones async en background.

---

## 10. Contract Testing

Todos los repositorios deben pasar:

```python
repository contract tests
```

---

# Requerimientos Técnicos

## 1. FastAPI

Debe incluir:

- routers,
- dependency injection,
- response models,
- async endpoints,
- validation.

---

## 2. SQLAlchemy

Implementar:

- modelos ORM,
- sesiones,
- persistencia,
- SQLite.

---

## 3. Pydantic

Crear:

- request schemas,
- response schemas,
- validaciones.

---

## 4. Testing

Implementar:

| Tipo | Requerido |
|---|---|
| Unit tests | ✅ |
| Integration tests | ✅ |
| Contract tests | ✅ |
| Property tests | ✅ |

---

## 5. Cobertura

Objetivo:

```text
>= 85%
```

---

## 6. AsyncIO

Usar:

- async/await,
- asyncio.gather,
- Semaphore.

---

# Requerimientos Arquitectónicos

## Debe existir separación clara

| Capa              | Responsabilidad   |
|---                |---                |
| Domain            | reglas negocio    |
| Application       | casos uso         |
| Infrastructure    | DB/APIs/cache     |
| API               | HTTP              |

---

## El dominio NO debe conocer:

- FastAPI,
- SQLAlchemy,
- HTTP,
- infraestructura.

---

## El sistema debe usar:

- Protocols,
- dependency injection,
- adapters,
- composition root.

---

# Requerimientos de Diseño

## Aplicar SOLID

| Principio | Aplicación esperada           |
|---        |---                            |
| SRP       | servicios pequeños            |
| OCP       | nuevas estrategias pricing    |
| LSP       | repositorios intercambiables  |
| ISP       | Protocols pequeños            |
| DIP       | use cases dependen puertos    |

---

# Requerimientos de Concurrencia

## Simulación IO-bound

Implementar:

```python
async send_notifications()
```

con:

- concurrencia,
- semáforo,
- medición tiempos.

Comparar:

- versión sync,
- versión async.

---

# Requerimientos ML

## Pipeline mínimo

Implementar:

```text
CSV -> Pandas -> Train -> Save -> Predict
```

---

## Herramientas

| Herramienta | Uso |
|---|---|
| Pandas | procesamiento datos |
| NumPy | arrays |
| scikit-learn | modelo ML |
| joblib | serialización |

---

# Requerimientos de Patrones

## Deben aparecer explícitamente

| Patrón | Uso |
|---|---|
| Strategy | pricing |
| Decorator | cache |
| Adapter | notificaciones externas |
| Factory/Provider | wiring dependencias |

---

# Requerimientos de TDD

Implementar primero tests para:

- pricing,
- create order,
- adapters,
- inferencia.

---

# Requerimientos de Performance

Medir:

- tiempo sync,
- tiempo async,
- profiling básico.

Usar:

- timeit,
- cProfile.

---

# Endpoints Requeridos

| Método | Endpoint | Descripción |
|---|---|---|
| POST | /orders | crear orden |
| GET | /orders | listar órdenes |
| GET | /orders/{id} | obtener orden |
| POST | /predict-premium | inferencia ML |

---

# Extras Opcionales (Nivel Senior)

## Opcional 1 — Redis cache

Reemplazar decorator local.

---

## Opcional 2 — JWT auth

Agregar autenticación.

---

## Opcional 3 — Docker

Dockerizar aplicación.

---

## Opcional 4 — CI/CD

GitHub Actions:

- lint,
- mypy,
- pytest,
- coverage.

---

## Opcional 5 — Observabilidad

Agregar:

- logging,
- tracing,
- métricas.

---

# Flujo Mental Esperado

```text
HTTP
↓
FastAPI Router
↓
DTO
↓
Use Case
↓
Ports / Protocols
↓
Adapters
↓
Infrastructure
```

---

# Conceptos que DEBEN verse reflejados

## Backend

- FastAPI
- SQLAlchemy
- Pydantic
- dependency injection
- async endpoints

---

## Arquitectura

- Hexagonal Architecture
- SOLID
- Protocols
- Ports & Adapters
- contract testing

---

## Concurrencia

- asyncio
- semaphore
- concurrent IO

---

## Ciencia de datos

- preprocessing
- training
- inference
- serialization

---

## Testing

- pytest
- fixtures
- parametrización
- property testing
- mocking

---

# Resultado Final Esperado

Al finalizar deberías tener:

✅ API profesional desacoplada
✅ arquitectura hexagonal
✅ patrones de diseño aplicados
✅ testing sólido
✅ inferencia ML funcional
✅ concurrencia async
✅ infraestructura intercambiable
✅ aplicación extensible

---

# Mentalidad Final del Laboratorio

El objetivo NO es únicamente que “funcione”.

El objetivo es aprender a construir software:

- mantenible,
- desacoplado,
- extensible,
- testeable,
- profesional.

---

# Nivel Aproximado del Proyecto

Este laboratorio se aproxima bastante a:

- backend engineer mid/senior,
- technical assessment real,
- arquitectura backend moderna,
- proyecto portfolio profesional.

# Comandos para ejecutar aplicacion 

- docker build -t orders-api .

- docker run -p 8000:8000 orders-api

http://localhost:8000/docs

# Base de datos

- docker run -p 8000:8000 -v ${PWD}/data:/app/data orders-api