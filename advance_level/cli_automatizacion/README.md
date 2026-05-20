# Módulo: Automatización y CLI con Typer

## Introducción

En este módulo se implementó una interfaz de línea de comandos (CLI) utilizando Typer para interactuar con la API del proyecto `proyecto_final`.

El objetivo principal fue construir herramientas de automatización reutilizando la arquitectura y la API previamente desarrolladas, integrando autenticación JWT, variables de entorno y entry points mediante Poetry.

La solución se construyó manteniendo la arquitectura existente y evitando duplicar lógica de negocio.

---

# Objetivos del módulo

## Objetivo 1
### Construir CLIs productivas y mantenibles

Se implementó una CLI utilizando Typer con comandos para:

- autenticación,
- listar órdenes,
- listar órdenes por id,
- crear órdenes,
- eliminar órdenes.

La CLI consume directamente la API FastAPI existente.

---

## Objetivo 2
### Integrar automatizaciones del proyecto

La CLI se integró al proyecto mediante:

- Poetry,
- entry points,
- variables de entorno,
- autenticación JWT.

Esto permite ejecutar tareas operativas desde terminal de manera reutilizable y desacoplada.

---

# Tecnologías utilizadas

- Typer
- Requests
- Poetry
- FastAPI
- JWT Authentication

---

# Estructura implementada

```text
src/
└── proyecto_final/
    ├── api/
    ├── domain/
    ├── infrastructure/
    └── cli/
        ├── __init__.py
        └── main.py
```

---

# Implementación de la CLI

La CLI fue desarrollada utilizando Typer.

Se creó el archivo:

```text
src/proyecto_final/cli/main.py
```

---

# Comandos implementados

## Login

Permite autenticarse contra la API utilizando JWT.

```bash
poetry run orders-cli login <username> <password>
```

---

## Listar órdenes

Consume el endpoint protegido de listado de órdenes.

```bash
poetry run orders-cli list-orders --strategy regular
```

---

## Obtener por Id

Consume el endpoint DELETE de órdenes.

```bash
poetry run orders-cli get-order-by-id 1 --strategy regular
```

---

## Crear orden

Consume el endpoint de creación de órdenes.

```bash
poetry run orders-cli create-order Alberto
```

---

## Eliminar orden

Consume el endpoint DELETE de órdenes.

```bash
poetry run orders-cli delete-order 1
```

---

# Integración con JWT

La API ya contaba con autenticación JWT implementada mediante:

- login endpoint,
- access tokens,
- validación de usuario autenticado.

La CLI fue adaptada para:

1. autenticarse,
2. guardar el token,
3. reutilizar el token automáticamente,
4. enviar el header Authorization.

---

# Persistencia de token

El token JWT se almacena localmente en:

```text
~/.orders_cli_token.json
```

Esto evita tener que autenticarse manualmente en cada ejecución.

---

# Variables de entorno

La configuración de la API se realizó mediante variables de entorno utilizando:

```python
os.getenv("API_URL")
```

Configuración implementada:

```python
BASE_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000",
)
```

---

# Fundamentación

Esto permite:

- desacoplar configuración del código,
- reutilizar la CLI en diferentes entornos,
- cambiar URLs sin modificar código fuente.

El fallback local garantiza funcionamiento inmediato durante desarrollo.

---

# Entry point con Poetry

Se agregó un entry point en:

```toml
[tool.poetry.scripts]
orders-cli = "proyecto_final.cli.main:app"
```

---

# Fundamentación

Esto permite ejecutar la CLI como un comando real:

```bash
poetry run orders-cli
```

sin necesidad de ejecutar directamente archivos Python.

---

# Consumo de API

La CLI consume endpoints HTTP reales utilizando la librería:

```python
requests
```

La solución evita:

- acceso directo a base de datos,
- duplicación de lógica,
- bypass de seguridad.

---

# Fundamentación

Esto mantiene separación de responsabilidades y reutiliza completamente la API ya implementada.

La CLI funciona como cualquier cliente HTTP externo real.

---

# Comandos utilizados

## Instalar dependencias

```bash
poetry add typer requests
```

---

## Reinstalar entry points

```bash
poetry install
```

---

## Levantar API

```bash
poetry run uvicorn proyecto_final.api.main:app --reload
```

---

## Login

```bash
poetry run orders-cli login admin 123456
```

---

## Listar órdenes

```bash
poetry run orders-cli list-orders --strategy regular
```

---

## Crear orden

```bash
poetry run orders-cli create-order Alberto
```

---

## Eliminar orden

```bash
poetry run orders-cli delete-order 1
```

---

# Flujo implementado

```text
CLI Typer
    ↓
Requests HTTP
    ↓
FastAPI
    ↓
JWT Validation
    ↓
Orders API
```

---

# Conceptos aplicados

Durante este módulo se aplicaron:

- automatización de tareas,
- CLIs modernas con Typer,
- configuración externa,
- autenticación JWT,
- consumo de APIs,
- integración con Poetry,
- reutilización de arquitectura existente.

---

# Conclusión

Este módulo permitió integrar una interfaz de línea de comandos completamente funcional sobre la API existente del proyecto.

La solución implementada reutiliza:

- seguridad JWT,
- endpoints reales,
- arquitectura existente,
- configuración desacoplada.

Los principales aprendizajes incluyen:

- construcción de CLIs mantenibles,
- automatización operativa,
- consumo de APIs protegidas,
- configuración mediante variables de entorno,
- integración con Poetry mediante entry points.

La implementación final representa una aproximación profesional a herramientas operativas utilizadas frecuentemente en proyectos reales.
