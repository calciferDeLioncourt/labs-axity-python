# Módulo: Empaquetado, Distribución y CI/CD

## Introducción

En este módulo se trabajó sobre el proyecto `proyecto_final` con el objetivo de convertir la aplicación en un artefacto distribuible, contenerizado y automatizado mediante pipelines de integración continua.

El enfoque principal del laboratorio fue mantener la arquitectura previamente construida y agregar capacidades de:

- empaquetado,
- distribución,
- contenerización,
- automatización,
- integración continua,
- publicación de artefactos reproducibles.

La implementación se realizó utilizando:

- Poetry
- Docker
- GitHub Actions
- Docker Hub
- FastAPI

---

# Objetivos del módulo

## Objetivo 1
### Empaquetar, contenerizar y automatizar pipelines

Este objetivo se cumplió mediante:

- generación de wheels,
- construcción de imágenes Docker,
- automatización de validaciones y builds en GitHub Actions.

---

## Objetivo 2
### Publicar artefactos reproducibles

Se generaron artefactos reutilizables y reproducibles:

- paquete wheel (`.whl`)
- imagen Docker
- pipeline automatizado de construcción

Esto garantiza que el proyecto pueda ejecutarse de forma consistente en diferentes entornos.

---

# Estructura utilizada

El proyecto mantuvo la estructura basada en `src` y Poetry:

```text
proyecto_final/
│
├── src/
│   └── proyecto_final/
│
├── tests/
│
├── Dockerfile
├── .dockerignore
├── pyproject.toml
│
└── .github/
    └── workflows/
        └── ci.yml
```

---

# Empaquetado con Poetry

## Configuración del paquete

En `pyproject.toml` se definió:

```toml
packages = [
    { include = "proyecto_final", from = "src" }
]
```

Esto permite que Poetry identifique correctamente el paquete principal.

---

# Generación del wheel

Se utilizó el siguiente comando:

```bash
poetry build
```

Este comando generó:

```text
dist/
├── proyecto_final-0.1.0.tar.gz
└── proyecto_final-0.1.0-py3-none-any.whl
```

---

# Fundamentación

El archivo `.whl` representa un artefacto distribuible e instalable del proyecto.

Esto permite:

- reutilización,
- distribución,
- despliegue,
- instalación automatizada,
- reproducibilidad.

---

# Docker multistage

Se implementó un `Dockerfile` utilizando multistage builds.

## Características implementadas

- imagen base `python:slim`
- separación builder/runtime
- reducción de tamaño de imagen
- aislamiento del entorno
- soporte para FastAPI y Uvicorn

---

# Docker ignore

Se agregó un archivo:

```text
.dockerignore
```

para excluir:

- cachés,
- entornos virtuales,
- builds previos,
- bases de datos locales,
- archivos temporales.

---

# GitHub Actions

Se implementó un pipeline CI en:

```text
.github/workflows/ci.yml
```

---

# Pipeline implementado

El workflow ejecuta automáticamente:

1. Checkout del repositorio
2. Configuración de Python
3. Instalación de Poetry
4. Instalación de dependencias
5. Lint con Ruff
6. Type-check con mypy
7. Ejecución de tests
8. Build del paquete
9. Build Docker
10. Push al registry

---

# Lint y type-check

## Ruff

```bash
poetry run ruff check .
```

## mypy

```bash
poetry run mypy src
```

---

# Testing automatizado

```bash
poetry run pytest
```

---

# Publicación en Docker Hub

Se configuró integración con Docker Hub utilizando:

- secrets de GitHub,
- login automático,
- push automático de imágenes.

---

# Secrets configurados

```text
DOCKER_USERNAME
DOCKER_PASSWORD
```

---

# Resultado

La imagen fue publicada correctamente en Docker Hub:

```text
albertohc02/proyecto_final:latest
```

---

# Comandos utilizados

## Instalar dependencias

```bash
poetry install
```

## Ejecutar tests

```bash
poetry run pytest
```

## Ejecutar lint

```bash
poetry run ruff check .
```

## Ejecutar type-check

```bash
poetry run mypy src
```

## Generar wheel

```bash
poetry build
```

## Build Docker local

```bash
docker build -t proyecto_final .
```

## Ejecutar contenedor

```bash
docker run -p 8000:8000 proyecto_final
```

## Descargar imagen desde Docker Hub

```bash
docker pull albertohc02/proyecto_final:latest
```

---

# Flujo CI/CD implementado

```text
git push
    ↓
GitHub Actions
    ↓
Lint
    ↓
Type-check
    ↓
Tests
    ↓
Build wheel
    ↓
Build Docker
    ↓
Push Docker Hub
```

---

# Conclusión

Este módulo permitió transformar el proyecto en una aplicación preparada para distribución y despliegue automatizado.

Los principales aprendizajes incluyen:

- empaquetado reproducible,
- construcción de wheels,
- contenerización moderna,
- multistage Docker,
- integración continua,
- automatización de validaciones,
- publicación de imágenes,
- uso de registries,
- manejo seguro de credenciales mediante secrets.

La solución final representa un flujo moderno de CI/CD utilizado comúnmente en entornos profesionales.
