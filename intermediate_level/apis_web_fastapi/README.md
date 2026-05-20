# Laboratorio — APIs Web con FastAPI

## Módulo
APIs web con FastAPI (Automatización)

---

# Objetivo del laboratorio

El propósito de este laboratorio fue construir una API REST moderna utilizando FastAPI y SQLAlchemy, aplicando conceptos reales de arquitectura backend, validación, autenticación y testing.

A diferencia de un CRUD tradicional basado únicamente en funciones y consultas directas, el ejercicio se desarrolló siguiendo una arquitectura desacoplada por capas, incorporando principios utilizados en aplicaciones profesionales modernas.

---

# Objetivos cumplidos

Durante el laboratorio se implementaron los siguientes objetivos:

- Exponer endpoints HTTP utilizando FastAPI.
- Implementar validaciones automáticas mediante Pydantic.
- Construir un CRUD completo de órdenes.
- Implementar autenticación JWT básica.
- Proteger endpoints mediante OAuth2 Bearer Token.
- Utilizar Dependency Injection con Depends().
- Integrar SQLAlchemy ORM para persistencia.
- Generar documentación OpenAPI automática.
- Implementar pruebas de integración con SQLite temporal.
- Aplicar logging y manejo correcto de errores HTTP.

---

# Arquitectura implementada

El proyecto fue organizado utilizando una arquitectura multicapa:

```text
app/
│
├── core/
├── database/
├── dependencies/
├── routers/
├── schemas/
├── services/
└── tests/
```

La separación de responsabilidades permitió desacoplar:
- lógica HTTP,
- lógica de negocio,
- persistencia,
- validaciones,
- dependencias,
- autenticación.

---

# JWT Authentication

Se implementó autenticación basada en JWT utilizando:
- pyjwt
- OAuth2PasswordBearer
- OAuth2PasswordRequestForm

Flujo implementado:

```text
Login -> JWT -> Authorization Bearer -> Endpoint protegido
- user: admin
- password: admin123
```

---

# OpenAPI y Swagger

FastAPI generó automáticamente:

```text
/docs
```

Esto permitió:
- visualizar endpoints,
- probar requests,
- validar schemas,
- autenticar mediante JWT.

---

# Testing de integración

Se implementaron pruebas utilizando:
- pytest
- TestClient
- SQLite in-memory

Casos probados:
- health check,
- login válido,
- login inválido,
- creación de órdenes,
- validaciones incorrectas.

---

# Herramientas de calidad utilizadas

Se integraron herramientas modernas de calidad:

- black
- isort
- ruff
- mypy
- pytest
- pre-commit

---
