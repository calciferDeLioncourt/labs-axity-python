# 🚀 Laboratorio Integrador — Fundamental Level Python

# 🎯 Objetivo General

Construir una aplicación Python completa que integre todos los conocimientos aprendidos durante el Fundamental Level:

* manejo de archivos
* logging
* typing
* validación
* Pydantic
* dataclasses
* decoradores
* resiliencia HTTP
* streaming
* procesamiento de datos
* serialización
* buenas prácticas
* herramientas de calidad

El proyecto simulará un sistema real de:

# 📦 "Sincronización de Productos desde API Externa"

---

# 🧠 Escenario

Una empresa necesita:

1. Consumir productos desde una API pública
2. Descargar imágenes de productos
3. Validar información recibida
4. Procesar métricas
5. Exportar reportes JSON
6. Registrar eventos mediante logging
7. Aplicar resiliencia HTTP
8. Mantener calidad de código mediante tooling

---

# 🎯 Objetivos Técnicos

## ✅ Aplicar programación Pythonic

* decoradores
* generators
* comprehensions
* context managers

---

## ✅ Aplicar typing moderno

* Literal
* TypedDict
* Protocol
* type hints

---

## ✅ Manejar archivos de forma segura

* pathlib
* JSON
* CSV
* streaming

---

## ✅ Construir cliente HTTP robusto

* httpx
* retries
* timeouts
* exponential backoff
* manejo de errores

---

## ✅ Aplicar modelado de datos

* dataclasses
* Pydantic
* serialización

---

## ✅ Aplicar tooling profesional

* poetry
* black
* ruff
* isort
* mypy
* pre-commit

---

# 📁 Estructura sugerida

```text
integrador_fundamental_level/
│
├── data/
│   ├── products.json
│   ├── metrics.json
│   └── downloads/
│
├── logs/
│   └── app.log
│
├── main.py
├── pyproject.toml
├── .pre-commit-config.yaml
└── README.md
```

---

# 🧩 Requerimientos Funcionales

# 1️⃣ Consumir API pública

Utilizar:

```python
httpx
```

API sugerida:

```text
https://fakestoreapi.com/products
```

---

# Debe incluir

## ✅ timeout

```python
timeout=5.0
```

---

## ✅ retries

Usar decorador:

```python
@retry(...)
```

---

## ✅ exponential backoff

Ejemplo:

```python
delay * (2 ** (attempt - 1))
```

---

## ✅ manejo de errores HTTP

Manejar:

* 404
* timeout
* RequestError
* 500

---

# 2️⃣ Validar datos con Pydantic

Crear:

```python
ProductIn(BaseModel)
```

Campos sugeridos:

```python
id: int
name: str
price: float
category: str
image: str
status: Literal[
    "active",
    "inactive",
]
```

---

# Validaciones sugeridas

## price > 0

## name mínimo 3 caracteres

## URL válida

---

# 3️⃣ Modelar entidad con dataclass

Crear:

```python
@dataclass(order=True)
class Product:
```

---

# Debe incluir

## propiedades derivadas

Ejemplo:

```python
def discounted_price()
```

---

## métodos de comportamiento

Ejemplo:

```python
print_summary()
```

---

# 4️⃣ Descargar imágenes por streaming

Usar:

```python
client.stream(...)
```

---

# Requisitos

## guardar en disco

```text
data/downloads/
```

---

## usar streaming

NO usar:

```python
response.content
```

---

# 5️⃣ Logging estructurado

Configurar:

```python
logging.basicConfig(...)
```

---

# Debe registrar

## INFO

* inicio proceso
* descargas
* métricas

---

## WARNING

* retries
* datos incompletos

---

## ERROR

* fallos HTTP
* fallos filesystem

---

## CRITICAL

* errores no recuperables

---

# 6️⃣ Exportar información

Generar:

## products.json

Productos procesados.

---

## metrics.json

Métricas del sistema.

Ejemplo:

```json
{
  "total_products": 20,
  "average_price": 1200,
  "downloaded_images": 18
}
```

---

# 7️⃣ Generador por lotes

Implementar:

```python
def batch_generator(...)
```

---

# Objetivo

Procesar productos en bloques.

Ejemplo:

```python
batch_size=5
```

---

# 8️⃣ Context manager de temporización

Crear:

```python
with TimerContextManager():
```

---

# Debe medir

* tiempo total
* duración de descargas
* duración de procesamiento

---

# 9️⃣ TypedDict para payloads

Implementar:

```python
class ProductPayload(TypedDict):
```

---

# 🔟 Protocol para impresión

Implementar:

```python
class Printable(Protocol):
```

---

# Debe requerir

```python
print_summary()
```

---

# 🧪 Casos de prueba sugeridos

## ✅ API responde correctamente

---

## ✅ timeout

---

## ✅ 404

---

## ✅ imagen inválida

---

## ✅ producto inválido

---

## ✅ archivo no existente

---

# 📊 Métricas sugeridas

* total productos
* promedio precio
* categorías únicas
* productos válidos
* productos inválidos
* imágenes descargadas
* tiempo total ejecución

---

# 🎯 Requisitos de Calidad

## Ejecutar:

```bash
poetry run ruff .
```

---

```bash
poetry run black .
```

---

```bash
poetry run isort .
```

---

```bash
poetry run mypy .
```

---

# Integrar:

```text
pre-commit
```

---

# 🚀 Extras opcionales

## Async con httpx.AsyncClient

---

## Descargas concurrentes

---

## Cache local

---

## CLI arguments

Ejemplo:

```bash
python main.py --limit 10
```

---

## Exportar CSV además de JSON

---

# 🧠 Qué evalúa este laboratorio

| Área        | Evaluación |
| ----------- | ---------- |
| Pythonic    | ✅          |
| Tipado      | ✅          |
| HTTP        | ✅          |
| Logging     | ✅          |
| Resiliencia | ✅          |
| Filesystem  | ✅          |
| Pydantic    | ✅          |
| Dataclasses | ✅          |
| Streaming   | ✅          |
| Decoradores | ✅          |
| Calidad     | ✅          |

---

# 🔥 Resultado esperado

Al finalizar tendrás:

* una aplicación Python completa
* estructura profesional
* resiliencia HTTP
* procesamiento real de datos
* validación robusta
* logging estructurado
* tipado moderno
* tooling profesional

Y honestamente:

👉 ya será muy cercano a un proyecto backend real.
