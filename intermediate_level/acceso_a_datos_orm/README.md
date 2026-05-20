# Laboratorio — Acceso a datos y ORM

## Objetivo del laboratorio

Implementar un sistema básico de persistencia utilizando SQLAlchemy ORM y SQLite, aplicando conceptos de:

- modelado relacional,
- relaciones ORM,
- sesiones y transacciones,
- validación con Pydantic,
- logging estructurado,
- migraciones con Alembic,
- y separación de responsabilidades.

---

# Tecnologías utilizadas

| Tecnología | Propósito |
|---|---|
| Python | Lenguaje principal |
| Poetry | Gestión de dependencias y entorno virtual |
| SQLAlchemy ORM | Persistencia y mapeo objeto-relacional |
| SQLite | Base de datos ligera |
| Alembic | Migraciones y versionado de esquema |
| Pydantic | Validación de datos |
| Logging | Observabilidad y trazabilidad |

---

# Arquitectura implementada

El laboratorio fue estructurado utilizando separación de responsabilidades.

```text
app/
│
├── database.py
├── logger.py
├── models.py
├── schemas.py
└── main.py
```

---

# Justificación de cada archivo

## database.py

Centraliza:
- engine SQLAlchemy,
- sesiones ORM,
- configuración de conexión,
- Base declarativa.

Esto evita:
- duplicación,
- conexiones dispersas,
- configuración inconsistente.

Además:
- facilita testing,
- reutilización,
- y mantenimiento.

---

## logger.py

Se reemplazó el uso de `print()` por logging estructurado.

Razones:
- mejor trazabilidad,
- control de severidad,
- integración futura con observabilidad,
- debugging profesional.

Uso de:
- `logger.info()`
- `logger.warning()`
- `logger.exception()`

---

## models.py

Define entidades ORM y relaciones.

Entidades implementadas:
- User
- Order
- OrderItem

Relaciones:
- User 1:N Order
- Order 1:N OrderItem

Esto permite:
- navegación entre objetos,
- sincronización automática de foreign keys,
- persistencia relacional transparente.

---

## schemas.py

Implementa validaciones mediante Pydantic.

Objetivo:
- validar datos antes de persistirlos,
- separar validación de persistencia.

Ejemplos:
- longitud mínima,
- restricciones numéricas,
- tipos de datos.

---

## main.py

Implementa:
- operaciones CRUD,
- flujo transaccional,
- persistencia ORM,
- consultas,
- logging,
- manejo de errores.

---

# Relación entre Pydantic y SQLAlchemy

Durante el laboratorio se identificó que:

```text
Pydantic != SQLAlchemy
```

Cada herramienta tiene una responsabilidad distinta.

| Herramienta | Responsabilidad |
|---|---|
| Pydantic | Validar |
| SQLAlchemy | Persistir |

Flujo correcto implementado:

```text
Input -> Pydantic -> ORM -> Database
```

---

# Relaciones ORM implementadas

## User -> Order

Un usuario puede tener múltiples órdenes.

```text
User 1:N Order
```

---

## Order -> OrderItem

Una orden puede contener múltiples productos.

```text
Order 1:N OrderItem
```

---

# Uso de cascade

Se implementó:

```python
cascade="all, delete-orphan"
```

Objetivo:
- mantener integridad referencial,
- evitar registros huérfanos,
- automatizar eliminación de entidades hijas.

---

# Manejo transaccional

Se utilizaron:
- `session.commit()`
- `session.rollback()`

Objetivo:
- garantizar atomicidad,
- evitar corrupción de datos,
- mantener consistencia.

---

# Uso de SQLite en memoria

Inicialmente se utilizó:

```text
sqlite+pysqlite:///:memory:
```

Ventajas:
- rapidez,
- ideal para pruebas,
- entorno efímero.

Posteriormente se migró a:

```text
sqlite:///app.db
```

para soportar migraciones Alembic persistentes.

---

# Migraciones con Alembic

Se implementó:
- inicialización Alembic,
- generación automática de migraciones,
- upgrade de esquema,
- sincronización ORM ↔ DB.

Comandos utilizados:

```bash
poetry run alembic init alembic
```

```bash
poetry run alembic revision --autogenerate
```

```bash
poetry run alembic upgrade head
```

---

# Problema encontrado con SQLite

Durante la migración para agregar:

```text
email UNIQUE
```

SQLite lanzó error debido a limitaciones en:

```sql
ALTER TABLE
ADD CONSTRAINT
```

---

# Solución implementada

Se utilizó:

```python
render_as_batch=True
```

y:

```python
op.batch_alter_table()
```

Esto permitió a Alembic:
- recrear tabla temporal,
- copiar datos,
- reconstruir esquema.

---


# Conclusión

El laboratorio permitió implementar un flujo backend moderno basado en:

```text
Validation -> ORM -> Migration -> Database
```

Además de introducir:
- separación de capas,
- persistencia profesional,
- migraciones versionadas,
- y manejo estructurado de datos.
