# Laboratorio — Concurrencia y Rendimiento

## Módulo
Concurrencia y rendimiento

---

# Objetivo del laboratorio

El objetivo principal de este laboratorio fue comprender los distintos modelos de concurrencia disponibles en Python y aprender a seleccionar la herramienta adecuada dependiendo del tipo de problema.

Durante el ejercicio se trabajó con:
- operaciones I/O-bound,
- operaciones CPU-bound,
- programación asíncrona,
- multiprocessing,
- benchmarking,
- profiling.

---

# Objetivos cumplidos

Durante el laboratorio se lograron los siguientes objetivos:

- Diferenciar problemas I/O-bound y CPU-bound.
- Comprender el impacto del GIL.
- Implementar concurrencia utilizando asyncio.
- Utilizar async/await y event loop.
- Ejecutar requests concurrentes con httpx.AsyncClient.
- Controlar concurrencia mediante semáforos.
- Comparar versiones síncronas y asíncronas.
- Implementar paralelismo real utilizando multiprocessing.
- Medir rendimiento con time.perf_counter.
- Realizar benchmarking con timeit.
- Identificar bottlenecks utilizando cProfile.

---

# Parte 1 — Fetcher síncrono

Se implementó un fetcher HTTP síncrono utilizando httpx.get() para establecer un baseline de rendimiento.

La ejecución fue completamente secuencial:
- request,
- espera,
- siguiente request.

Esto permitió observar claramente el comportamiento I/O-bound.

---

# Parte 2 — Fetcher asíncrono

Posteriormente se implementó una versión utilizando:
- asyncio,
- async/await,
- httpx.AsyncClient,
- asyncio.gather().

La concurrencia permitió reutilizar tiempos muertos de espera de red y reducir significativamente el tiempo total de ejecución.

---

# Parte 3 — Semáforos

Se agregó control de concurrencia utilizando asyncio.Semaphore.

El objetivo fue:
- limitar requests simultáneos,
- evitar saturación,
- introducir bounded concurrency.

Esto permitió comprender cómo sistemas reales controlan throughput y conexiones concurrentes.

---

# Parte 4 — CPU-bound

Se implementó un cálculo intensivo utilizando Fibonacci recursivo.

Esto permitió analizar:
- consumo real CPU,
- diferencias entre concurrencia y paralelismo,
- comportamiento del GIL.

---

# GIL

Se estudió el Global Interpreter Lock (GIL) y cómo afecta tareas CPU-bound en CPython.

Se comprobó experimentalmente que:
- threading no mejora significativamente cálculos CPU intensivos,
- multiprocessing sí permite paralelismo real.

---

# ThreadPoolExecutor

Se implementó concurrencia mediante ThreadPoolExecutor.

Los resultados mostraron tiempos prácticamente equivalentes a la ejecución secuencial debido al GIL.

---

# ProcessPoolExecutor

Posteriormente se implementó ProcessPoolExecutor.

Cada proceso ejecutó su propio interpreter Python y su propio GIL, permitiendo paralelismo real y mejoras significativas de rendimiento.

---

# Benchmarking y profiling

Se utilizaron:
- time.perf_counter,
- timeit,
- cProfile,
- pstats.

El objetivo fue:
- medir correctamente,
- identificar hotspots,
- evitar optimizaciones basadas únicamente en intuición.

---

# Arquitectura final

La solución quedó organizada de la siguiente manera:

src/
└── concurrencia_rendimiento/
    ├── sync_fetcher.py
    ├── async_fetcher.py
    ├── async_fetcher_semaphore.py
    ├── cpu_bound.py
    └── profiler.py

---
