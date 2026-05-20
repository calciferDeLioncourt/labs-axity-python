# 🧠 Módulo 5: Tipado Estático Opcional y Calidad

## 📚 Descripción

Este módulo se enfoca en el uso de tipado estático opcional en Python y herramientas de calidad de código para mejorar mantenibilidad, legibilidad y detección temprana de errores.

Se trabajó con:

- Type hints
- `Union`
- `Literal`
- `TypedDict`
- `Protocol`
- Validación estática con `mypy`
- Linters y formatters
- Integración con `pre-commit`

El laboratorio consistió en extender el tipado del código previo y validar el proyecto utilizando herramientas automáticas de análisis estático.

---

# 🎯 Objetivos cumplidos

## ✅ Anotar tipos y verificar estáticamente

Se agregaron anotaciones de tipos en:

- funciones
- clases
- parámetros
- retornos
- estructuras de datos

Además, se ejecutó:

```bash
poetry run mypy .
```

para verificar compatibilidad estática de tipos.

---

## ✅ Hacer cumplir PEP 8 y documentar excepciones

Se utilizaron herramientas automáticas para mantener estilo consistente:

- `black`
- `ruff`
- `isort`

También se integró:

```text
pre-commit
```

para automatizar validaciones antes de cada commit.

---

## ✅ Integrar linters y formatters

El proyecto quedó preparado para validaciones automáticas mediante:

- `pre-commit`
- `mypy`
- `ruff`
- `black`
- `isort`

---

# 🧪 Laboratorio implementado

## 📦 TypedDict

Se utilizó `TypedDict` para describir estructuras tipadas basadas en diccionarios.

---

## 📋 Literal Types

Se utilizó `Literal` para restringir valores válidos.

---

## 🖨️ Protocol

Se implementó un `Protocol` para definir comportamiento esperado.

---

## 📥 Pydantic y validación runtime

Se utilizó `BaseModel` para validar entradas externas.

---

## 🧪 Verificación con mypy

Se ejecutó análisis estático sobre el proyecto.

Errores detectados:

- tipos incompatibles
- valores inválidos para `Literal`
- estructuras no tipadas correctamente

---

# 🧠 Conceptos aplicados

- Type hints
- Tipado estático opcional
- `Union`
- `Literal`
- `TypedDict`
- `Protocol`
- Validación runtime
- Análisis estático
- PEP 8
- Ruff
- Black
- Isort
- Pre-commit
- Mypy

---

# 📁 Estructura del proyecto

```text
tipado_estatico_opcional_y_calidad/
│
├── main.py
├── pyproject.toml
├── .pre-commit-config.yaml
├── README.md
└── tests/
```

---

# 🚀 Ejecución

## Instalar dependencias

```bash
poetry install
```

## Instalar herramientas de desarrollo

```bash
poetry add --group dev mypy ruff black isort
```

## Ejecutar mypy

```bash
poetry run mypy .
```

## Ejecutar ruff

```bash
poetry run ruff .
```

## Ejecutar black

```bash
poetry run black .
```

---

# 📌 Resultado esperado

El sistema:

- valida tipos estáticamente
- detecta errores antes de ejecución
- mantiene formato consistente
- automatiza validaciones
- mejora mantenibilidad del código
