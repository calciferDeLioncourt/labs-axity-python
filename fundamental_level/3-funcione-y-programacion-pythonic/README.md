# 🧠 Módulo 3: Funciones y Programación “Pythonic”

## 📚 Descripción

Este módulo se enfoca en el diseño de funciones expresivas y reutilizables utilizando características avanzadas del lenguaje Python.

Se implementaron conceptos fundamentales del estilo “pythonic”, incluyendo:

- Decoradores
- Generadores
- Context managers
- Manejo flexible de argumentos
- Uso de `yield`
- Reutilización y separación de responsabilidades

El laboratorio simula un flujo de procesamiento por lotes con manejo de errores y medición de tiempo de ejecución.

---

# 🎯 Objetivos cumplidos

## ✅ Diseñar APIs de funciones claras y expresivas

Se diseñaron funciones con responsabilidades específicas y parámetros descriptivos.

Ejemplos:

```python
def dividir_en_lotes(datos, tamaño_lote):
```

```python
@retry(intentos=3, delay=1)
```

Estas funciones permiten reutilización y configuración flexible.

---

## ✅ Implementar decoradores y generadores útiles

### 🔁 Decorador de reintentos

Se implementó un decorador reutilizable que:

- captura excepciones
- reintenta operaciones fallidas
- aplica backoff exponencial
- permite parametrización

Ejemplo:

```python
@retry(intentos=3, delay=1)
```

### 📦 Generador por lotes

Se implementó un generador utilizando `yield` para dividir datos en lotes pequeños sin cargar estructuras innecesarias en memoria.

Ejemplo:

```python
yield lote
```

Esto permite procesamiento eficiente y escalable.

---

## ✅ Crear context managers para recursos

Se creó un context manager personalizado para medir tiempo de ejecución mediante:

- `__enter__`
- `__exit__`

Ejemplo:

```python
with Temporizador():
```

Este patrón automatiza la administración de recursos y separación de responsabilidades.

---

# 🧪 Laboratorio implementado

## 🔁 Decorador retry con backoff

El decorador implementa reintentos automáticos ante errores.

Características:

- configurable
- reusable
- backoff exponencial
- manejo de excepciones

---

## 📦 Procesamiento por lotes

Los datos se procesan en bloques utilizando generadores.

Ventajas:

- menor consumo de memoria
- procesamiento incremental
- flujo más eficiente

---

## ⏱️ Temporizador con context manager

El context manager mide automáticamente el tiempo total de ejecución del proceso.

---

# 🧠 Conceptos aplicados

- Funciones de orden superior
- Decoradores
- Closures
- Generadores
- Iteradores
- `yield`
- `with`
- Manejo de excepciones
- APIs expresivas
- Programación reusable

---

# 📁 Estructura del proyecto

```text
modulo-funciones/
│
├── main.py
├── pyproject.toml
├── README.md
└── tests/
```

---

# 🚀 Ejecución

## Instalar dependencias

```bash
poetry install
```

## Ejecutar proyecto

```bash
poetry run python main.py
```

---

# 📌 Resultado esperado

El sistema:

- procesa datos por lotes
- reintenta operaciones fallidas
- registra errores
- mide tiempo de ejecución
- demuestra reutilización de funciones

---
