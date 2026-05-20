# Laboratorio — Arquitectura Hexagonal (Puertos y Adaptadores)

## Módulo
Arquitectura Hexagonal (Puertos y Adaptadores)

---

# Objetivo del laboratorio

El objetivo principal de este laboratorio fue implementar una arquitectura desacoplada basada en el patrón:
- Ports and Adapters
- Hexagonal Architecture

El ejercicio buscó comprender cómo separar:
- reglas de negocio,
- casos de uso,
- infraestructura,
- frameworks,
- adaptadores externos.

---

# Objetivos cumplidos

Durante el laboratorio se lograron los siguientes objetivos:

- Separar dominio de infraestructura.
- Implementar puertos estables utilizando Protocols.
- Crear adaptadores intercambiables.
- Implementar casos de uso desacoplados.
- Integrar FastAPI sin contaminar el dominio.
- Aplicar dependency inversion.
- Implementar contract tests.
- Comprender el flujo de arquitectura hexagonal.

---

# Arquitectura general

La solución quedó organizada de la siguiente manera:

src/
└── hexagonal_architecture/
    ├── domain/
    │   ├── entities/
    │   └── ports/
    │
    ├── application/
    │   ├── dtos/
    │   └── use_cases/
    │
    ├── infrastructure/
    │   ├── repositories/
    │   └── notifications/
    │
    ├── api/
    │   └── main.py
    │
    └── tests/

---

# Parte 1 — Dominio

Se implementó una entidad Order utilizando dataclass.

La entidad representó:
- reglas negocio,
- información central del sistema.

Lo importante fue que el dominio permaneció completamente independiente de:
- FastAPI,
- SQLAlchemy,
- HTTP,
- JSON,
- infraestructura.

---

# Parte 2 — Puertos

Posteriormente se implementaron:
- OrderRepositoryPort
- NotificationPort

utilizando typing.Protocol.

Los puertos definieron contratos estables requeridos por el dominio y la aplicación.

El objetivo fue expresar:
“qué necesita el sistema”
sin definir:
“cómo se implementa”.

---

# Dependency Inversion Principle

Los casos de uso dependieron exclusivamente de abstracciones:
- puertos,
- contratos,
- Protocols.

y no de implementaciones concretas.

Esto permitió aplicar directamente Dependency Inversion Principle.

---

# Parte 3 — Application Layer

Se implementó CreateOrderUseCase como caso de uso principal.

La capa application tuvo la responsabilidad de:
- orquestar flujo,
- coordinar dependencias,
- ejecutar reglas aplicación,
- utilizar puertos.

---

# DTOs vs entidades

También se implementó CreateOrderDTO para separar:
- transporte datos,
- requests,
- boundaries,

de:
- entidades dominio.

Esto permitió evitar contaminación del dominio con estructuras externas.

---

# Parte 4 — Adaptadores

Posteriormente se implementaron múltiples adaptadores:
- MemoryOrderRepository
- SQLAlchemyOrderRepository
- HTTPNotificationAdapter

Cada adaptador implementó los contratos definidos por los puertos.

---

# Memory Repository

MemoryOrderRepository permitió:
- testing rápido,
- ejecución aislada,
- desarrollo simple.

---

# SQLAlchemy Repository

SQLAlchemyOrderRepository simuló persistencia SQL.

El objetivo fue demostrar que:
- la infraestructura puede reemplazarse,
- el caso de uso permanece intacto,
- el dominio no cambia.

---

# HTTP Notification Adapter

HTTPNotificationAdapter simuló integración HTTP externa.

Esto permitió demostrar cómo adaptadores encapsulan:
- APIs externas,
- servicios terceros,
- infraestructura variable.

---

# Parte 5 — Wiring e Inyección de Dependencias

Posteriormente se implementó wiring dentro de FastAPI.

El composition root fue responsable de:
- crear dependencias,
- ensamblar adaptadores,
- inyectar implementaciones concretas.

Lo importante fue que únicamente esta capa conoció:
- implementaciones reales,
- infraestructura concreta.

---

# FastAPI como delivery mechanism

Uno de los conceptos más importantes aprendidos fue que FastAPI no debe contener lógica negocio.

El endpoint únicamente:
- recibe requests,
- crea DTOs,
- llama casos uso,
- retorna respuestas.

La lógica principal permaneció dentro de application y domain.

---

# Parte 6 — Contract Testing

Finalmente se implementaron pruebas de contrato.

El objetivo fue validar que múltiples implementaciones:
- MemoryRepository
- SQLAlchemyRepository

cumplieran el mismo comportamiento esperado definido por el puerto.

Esto permitió garantizar:
- intercambiabilidad,
- compatibilidad,
- cumplimiento LSP.

---

# Testing desacoplado

La arquitectura permitió:
- pruebas aisladas,
- tests rápidos,
- dominio independiente,
- menor dependencia infraestructura.

Gracias al desacoplamiento implementado, los casos de uso pudieron probarse sin:
- FastAPI,
- bases de datos reales,
- HTTP real.

---

# Conceptos aprendidos

Durante el laboratorio se consolidaron conocimientos importantes:

- Hexagonal Architecture
- Ports and Adapters
- Clean Architecture
- dependency injection
- Protocols
- DTOs
- use cases
- contract testing
- structural typing
- dependency inversion
- adapters
- composition root

---

# Flujo arquitectónico

El flujo completo implementado fue:

FastAPI -> DTO -> Use Case -> Ports -> Adapters

Esto permitió desacoplar:
- framework,
- infraestructura,
- dominio.

