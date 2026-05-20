# 🧠 Módulo 4: Objetos y Modelos de Datos

## 📚 Descripción

Este módulo se enfoca en el modelado de entidades utilizando programación orientada a objetos y herramientas modernas de validación de datos en Python.

Se trabajó con:

- Clases y encapsulación
- `dataclasses`
- Métodos especiales (dunder methods)
- Propiedades derivadas
- Comparaciones automáticas
- Validación con Pydantic
- Serialización de datos

El laboratorio simula un sistema básico de órdenes de compra con validación de entradas y transformación entre modelos externos e internos.

---

# 🎯 Objetivos cumplidos

## ✅ Modelar entidades con comportamientos y validaciones

Se implementó una entidad `Order` utilizando `@dataclass`.

La entidad incluye:

- atributos tipados
- comportamiento interno
- propiedades derivadas
- comparación automática entre objetos
- manejo de etiquetas

---

## ✅ Serializar y validar entradas/salidas

Se utilizaron modelos Pydantic para:

- validar datos externos
- convertir tipos automáticamente
- serializar respuestas

---

# 🧪 Laboratorio implementado

## 📦 Entidad `Order` con `dataclass`

La entidad representa una orden de compra dentro del sistema.

Características implementadas:

- generación automática de constructor
- comparación automática
- representación legible
- cálculo derivado (`total`)
- manipulación de etiquetas

---

## 💰 Propiedades derivadas

Se implementó una propiedad calculada mediante `@property`.

Esto permite calcular automáticamente el total de la orden sin almacenar valores redundantes.

---

## ⚖️ Comparaciones automáticas

La entidad utiliza:

```python
@dataclass(order=True)
```

Lo que habilita comparaciones automáticas entre instancias.

---

## ✅ Validación con Pydantic

Se implementó validación de datos de entrada utilizando modelos Pydantic.

Reglas aplicadas:

- longitud mínima de cadenas
- valores numéricos positivos
- validación automática de tipos

---

## 🔄 Conversión entre modelos

Se implementó una conversión explícita entre:

- modelo externo (`OrderIn`)
- entidad interna (`Order`)
- modelo serializable (`OrderOut`)

---

# 🧠 Conceptos aplicados

- Programación orientada a objetos
- Encapsulación
- `dataclass`
- `@property`
- Dunder methods
- Comparaciones automáticas
- Validación de datos
- Serialización
- Transformación de modelos
- Tipado estático
- Diseño de entidades

---

# 🚀 Ejecución

## Instalar dependencias

```bash
poetry install
```

## Instalar Pydantic

```bash
poetry add pydantic
```

## Ejecutar proyecto

```bash
poetry run python main.py
```

---

# 📌 Resultado esperado

El sistema:

- valida órdenes de entrada
- crea entidades internas
- calcula totales automáticamente
- compara órdenes
- serializa resultados
- detecta errores de validación
