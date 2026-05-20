# 1) Entorno y Herramientas

## Creación de proyecto con poetry:

```bash
poetry new 1-entorno-y-herramientas
cd 1-entorno-y-herramientas
poetry install
```

## Verificar que el entorno funciona

```bash
poetry run python --version
```

## Activar entorno

```bash
poetry shell
```

## Instalar herramientas del módulo

```bash
poetry add black isort ruff pre-commit --group dev
```

- **Black**: formato automáticos
- **Ruff**: Errores y estilos
- **isort**: ordenar imports

## Ejecutar herramienta manual

```bash
poetry run ruff check .
poetry run black .
poetry run isort .
```

# 2) Entorno y Herramientas

## Instalar herramientas del módulo

```bash
poetry add pre-commit --group dev
```

- **pre-commit**: automatiza todo

## Crear archivo .pre-commit-config.yaml

## Activar

```bash
poetry run pre-commit install
```

## Ejecutar automatizacion

```bash
git add .
git commit -m "first-commit"
```

# Ejercicio PEP 8/ PEP 20

```bash
poetry run python main.py
```