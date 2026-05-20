# Glosario y referencia rápida — Fundamental Level Python Backend

## 1. pathlib

### Crear rutas

```python
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
```

### Crear directorios

```python
DATA_DIR.mkdir(
    parents=True,
    exist_ok=True,
)
```

### Conceptos

- `parents=True` crea directorios intermedios.
- `exist_ok=True` evita error si ya existe.
- `Path.exists()` valida existencia.
- `Path.read_text()` lee archivos de texto.

---

# 2. Logging

## Configuración básica

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(message)s"
    ),
)

logger = logging.getLogger(__name__)
```

## Niveles

| Nivel | Uso |
|---|---|
| DEBUG | información detallada |
| INFO | flujo normal |
| WARNING | situación inesperada |
| ERROR | fallo recuperable |
| CRITICAL | fallo grave |

---

# 3. Dataclasses

## Definición

```python
from dataclasses import dataclass

@dataclass
class Product:
    id: int
    title: str
    price: float
```

## Ventajas

- genera `__init__()` automáticamente
- genera `__repr__()`
- menos boilerplate
- ideal para entidades

## Serialización

```python
from dataclasses import asdict

asdict(product)
```

---

# 4. TypedDict

## Definición

```python
from typing import TypedDict

class ProductPayload(TypedDict):
    id: int
    title: str
    price: float
```

## Uso

Describe la forma esperada de un diccionario.

Ideal para:
- payloads JSON
- responses API
- estructuras temporales

## Diferencia vs BaseModel

| TypedDict | BaseModel |
|---|---|
| solo typing | valida runtime |
| no transforma datos | valida y serializa |
| ligero | más robusto |

---

# 5. Pydantic

## Modelo

```python
from pydantic import BaseModel, Field

class ProductIn(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=3)
```

## Validación

```python
product = ProductIn(**raw_product)
```

## Significado de **

Convierte:

```python
{
    "id": 1,
    "title": "Laptop"
}
```

en:

```python
ProductIn(
    id=1,
    title="Laptop",
)
```

---

# 6. Protocol

## Definición

```python
from typing import Protocol

class Printable(Protocol):

    def print_summary(self) -> None:
        ...
```

## Concepto

Cualquier clase que implemente:

```python
print_summary()
```

será compatible.

## Duck typing tipado

No importa herencia.
Importa estructura.

---

# 7. Generators

## Ejemplo

```python
def batch_generator(
    items,
    batch_size,
):

    for index in range(
        0,
        len(items),
        batch_size,
    ):

        yield items[
            index:index + batch_size
        ]
```

## yield

Entrega valores poco a poco.

## Ventajas

- menor memoria
- procesamiento incremental
- ideal para ETLs
- ideal para datasets grandes

---

# 8. Context Managers

## Uso

```python
with open("file.txt") as file:
```

## Custom Context Manager

```python
class TimerContextManager:

    def __enter__(self):
        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):
        pass
```

## Concepto

- `__enter__()` se ejecuta al entrar
- `__exit__()` se ejecuta al salir

Incluso si ocurre una excepción.

---

# 9. HTTP con httpx

## Cliente

```python
client = httpx.Client(
    timeout=5.0,
    http2=True,
)
```

## GET JSON

```python
response = client.get(url)

data = response.json()
```

## Streaming

```python
with client.stream(
    "GET",
    url,
) as response:
```

## Cuándo usar stream

| Caso | stream |
|---|---|
| imágenes | sí |
| videos | sí |
| archivos grandes | sí |
| JSON normal | no normalmente |

---

# 10. Retry Decorator

## Decorador

```python
@retry(
    attempts=3,
    delay=2,
)
```

## Backoff exponencial

```python
delay * (2 ** (attempt - 1))
```

## Concepto

Cada intento espera más tiempo.

Ejemplo:

- intento 1 → 2s
- intento 2 → 4s
- intento 3 → 8s

---

# 11. NonRetryableError

## Uso

```python
class NonRetryableError(Exception):
    pass
```

## Objetivo

Evitar retries en errores definitivos.

Ejemplo:

```python
if status_code == 404:
    raise NonRetryableError()
```

---

# 12. JSON Export

## Exportar

```python
json.dump(
    data,
    file,
    indent=4,
    ensure_ascii=False,
)
```

## ensure_ascii=False

Permite caracteres UTF-8 correctamente.

---

# 13. ZoneInfo

## Uso

```python
from zoneinfo import ZoneInfo

ZoneInfo("America/Mexico_City")
```

## Windows

Instalar:

```bash
poetry add tzdata
```

---

# 14. Poetry

## Instalar dependencias

```bash
poetry add httpx
```

## HTTP2

```bash
poetry add "httpx[http2]"
```

## Ejecutar proyecto

```bash
poetry run python main.py
```

## Ejecutar mypy

```bash
poetry run mypy .
```

---

# 15. mypy

## Objetivo

Validar tipos estáticamente.

## Ejemplo error

```python
status="invalid"
```

cuando se esperaba:

```python
Literal[
    "pending",
    "completed",
]
```

---

# 16. Arquitectura aprendida

## Flujo completo del proyecto integrador

```text
API
↓
TypedDict
↓
Pydantic Validation
↓
Entity (dataclass)
↓
Batch Processing
↓
Streaming Downloads
↓
Metrics
↓
JSON Export
```

---

# 17. Conceptos backend importantes aprendidos

## Resiliencia

Capacidad de recuperarse de errores.

## Streaming

Procesar datos sin cargarlos completos en memoria.

## Validación

Verificar estructura y reglas de negocio.

## Serialización

Convertir objetos → JSON.

## Separation of Concerns

Separar responsabilidades.

## Typing

Describir contratos y estructuras de datos.

## Resource Management

Liberar correctamente:
- archivos
- conexiones
- streams

---

# 18. Nivel alcanzado

Con el laboratorio integrador ya practicaste:

- arquitectura backend básica
- integración HTTP
- pipelines de datos
- validación profesional
- retries y resiliencia
- streaming
- typing moderno
- modelado de entidades
- exportación y persistencia
- logging estructurado

Esto ya está bastante por encima de un “curso básico Python”.

