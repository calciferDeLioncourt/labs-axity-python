# 🧠 Módulo 7: HTTP y Consumo de APIs

## 📚 Descripción

Este módulo se enfocó en la construcción de clientes HTTP robustos utilizando `httpx`, aplicando conceptos de resiliencia, manejo de errores y descarga eficiente de archivos mediante streaming.

Se trabajó con:

- httpx
- HTTP/2
- timeouts
- retries
- exponential backoff
- streaming
- logging
- manejo de errores HTTP

---

# 🎯 Objetivos cumplidos

## ✅ Construir clientes HTTP robustos

Se implementó un cliente HTTP utilizando:

```python
httpx.Client(...)
```

Características configuradas:

- timeouts
- soporte HTTP/2
- follow redirects
- streaming de respuestas

---

## ✅ Gestionar resiliencia y errores

Se implementaron:

- retries automáticos
- exponential backoff
- manejo de errores HTTP
- errores no recuperables
- logging estructurado

---

# 🧪 Laboratorio implementado

## 🌐 Cliente HTTP con httpx

Se utilizó:

```python
httpx.Client(
    timeout=TIMEOUT,
    http2=True,
    follow_redirects=True,
)
```

---

## ⏰ Timeouts

Se configuró:

```python
TIMEOUT = 5.0
```

Esto evita bloqueos indefinidos.

---

## 🔁 Decorador retry

Se reutilizó y mejoró el decorador implementado previamente.

Ejemplo:

```python
@retry(
    attempts=3,
    delay=2,
)
```

---

## 📈 Exponential Backoff

El tiempo de espera entre reintentos aumenta progresivamente.

Implementación:

```python
delay * (2 ** (attempt - 1))
```

---

## 🚫 Errores no recuperables

Se implementó:

```python
class NonRetryableError(Exception):
```

para distinguir errores que no deben reintentarse.

Ejemplo:

- HTTP 404
- recurso inexistente

---

## 📥 Streaming de respuestas

Se utilizó:

```python
client.stream(...)
```

junto con:

```python
response.iter_bytes()
```

Ventajas:

- menor uso de memoria
- descarga eficiente
- soporte para archivos grandes

---

## 💾 Escritura binaria

Se utilizó:

```python
mode="wb"
```

para guardar archivos correctamente.

---

## 🪵 Logging estructurado

Se configuró:

```python
logging.basicConfig(...)
```

Niveles utilizados:

- INFO
- WARNING
- ERROR
- CRITICAL

---

## 🧠 Manejo de errores HTTP

Se manejaron:

```python
httpx.TimeoutException
```

```python
httpx.HTTPStatusError
```

```python
httpx.RequestError
```

```python
OSError
```

---

# 🧠 Conceptos aplicados

- HTTP
- clientes HTTP
- HTTP/2
- timeouts
- retries
- exponential backoff
- resiliencia
- streaming
- manejo de errores
- logging
- decoradores
- wrappers
- context managers

---

# 📁 Estructura del proyecto

```text
http_y_consumo_de_apis/
│
├── downloads/
│   └── sample_image.jpg
│
├── main.py
├── pyproject.toml
└── README.md
```

---

# 🚀 Dependencias instaladas

## httpx con soporte HTTP/2

```bash
poetry add "httpx[http2]"
```

---

# 🚀 Ejecución

```bash
poetry run python main.py
```

---

# 📌 Resultado esperado

El sistema:

- crea cliente HTTP robusto
- descarga archivos por streaming
- maneja timeouts
- aplica retries automáticos
- utiliza exponential backoff
- registra logs estructurados
- maneja errores HTTP
- evita retries innecesarios

---