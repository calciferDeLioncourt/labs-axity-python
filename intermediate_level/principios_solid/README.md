# Laboratorio — Principios SOLID aplicados en Python

## Módulo
Principios SOLID aplicados en Python

---

# Objetivo del laboratorio

El objetivo principal de este laboratorio fue aplicar los principios SOLID utilizando un enfoque idiomático y pythonic.

El ejercicio buscó comprender cómo SOLID ayuda a:
- reducir acoplamiento,
- mejorar extensibilidad,
- facilitar testing,
- separar responsabilidades,
- desacoplar dominio e infraestructura.

---

# Objetivos cumplidos

Durante el laboratorio se lograron los siguientes objetivos:

- Aplicar principios SOLID sobre servicios y dominio.
- Reducir acoplamiento entre lógica e infraestructura.
- Implementar inversión de dependencias.
- Utilizar Protocols como puertos.
- Crear implementaciones intercambiables.
- Verificar sustitución mediante LSP.
- Mejorar testabilidad.
- Implementar provider/factory patterns.

---

# Arquitectura general

La solución se organizó siguiendo una estructura desacoplada:

src/
└── solid_python/
    ├── domain/
    ├── protocols/
    ├── repositories/
    ├── services/
    ├── providers/
    └── main.py

---

# Parte 1 — Dominio

Se implementó un modelo Order utilizando dataclass.

El dominio permaneció:
- simple,
- desacoplado,
- independiente de infraestructura.

---

# Parte 2 — Protocols

Se implementó OrderRepositoryProtocol utilizando typing.Protocol.

El protocolo definió el contrato mínimo requerido:
- save()
- get_all()

Esto permitió desacoplar el servicio de implementaciones concretas.

---

# Structural Typing

Se trabajó con typing estructural.

No fue necesario heredar explícitamente del protocolo.

Una implementación fue considerada válida siempre que cumpliera:
- métodos requeridos,
- firmas compatibles.

---

# Parte 3 — Dependency Inversion Principle

El servicio OrderService dependió exclusivamente de:

OrderRepositoryProtocol

y no de:
- SQLAlchemy,
- listas,
- archivos,
- detalles infraestructura.

Esto implementó directamente DIP.

---

# Parte 4 — Memory Repository

Se implementó MemoryOrderRepository como almacenamiento en memoria.

Esto permitió:
- pruebas rápidas,
- testing aislado,
- bajo acoplamiento.

---

# Parte 5 — SQL Repository

Posteriormente se implementó SQLOrderRepository.

El objetivo fue demostrar que nuevas implementaciones podían agregarse sin modificar el servicio.

---

# Parte 6 — LSP

Se verificó que:
- MemoryOrderRepository
- SQLOrderRepository

podían sustituirse entre sí sin romper comportamiento.

Esto permitió demostrar Liskov Substitution Principle.

---

# Parte 7 — OCP

Posteriormente se agregó FileOrderRepository para persistencia JSON.

La nueva funcionalidad fue agregada:
- sin modificar el servicio,
- sin romper código existente.

Esto permitió demostrar Open/Closed Principle.

---

# Parte 8 — Testabilidad

Gracias al desacoplamiento implementado, las pruebas pudieron ejecutarse utilizando únicamente MemoryOrderRepository.

Esto evitó:
- bases de datos,
- infraestructura real,
- mocks complejos.

---

# Parte 9 — Provider Pattern

Se implementó get_repository() como provider/factory centralizado.

El provider permitió:
- centralizar composición,
- desacoplar main,
- seleccionar implementaciones dinámicamente.

---

# Parte 10 — runtime_checkable

Finalmente se exploró @runtime_checkable para validar Protocols utilizando isinstance().

Esto permitió:
- validación runtime,
- verificación explícita de contratos.

---

# Principios SOLID aplicados

| Principio | Aplicación |
|---|---|
| SRP | separación dominio/servicio/repositorio |
| OCP | nuevas implementaciones sin modificar servicio |
| LSP | repositorios intercambiables |
| ISP | protocolo pequeño y específico |
| DIP | servicio depende de abstracción |

---
