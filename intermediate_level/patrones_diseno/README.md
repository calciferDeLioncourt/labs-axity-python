# Laboratorio — Patrones de diseño

## Módulo
Patrones de diseño

---

# Objetivo del laboratorio

El objetivo principal de este laboratorio fue implementar patrones de diseño utilizando un enfoque práctico y pythonic.

El ejercicio buscó comprender:
- qué problema resuelve cada patrón,
- cuándo utilizarlo,
- cómo reducir acoplamiento,
- cómo mejorar extensibilidad,
- cómo integrar patrones con testing y SOLID.

---

# Objetivos cumplidos

Durante el laboratorio se lograron los siguientes objetivos:

- Implementar patrones relevantes utilizando ejemplos reales.
- Reducir acoplamiento entre componentes.
- Mejorar extensibilidad del sistema.
- Implementar comportamiento intercambiable.
- Agregar funcionalidades mediante decorators.
- Adaptar proveedores externos incompatibles.
- Validar comportamiento mediante pytest.

---

# Arquitectura general

La solución quedó organizada de la siguiente manera:

src/
└── patrones_diseno/
    ├── pricing/
    ├── cache/
    ├── adapters/
    ├── payments/
    ├── protocols/
    └── main.py

tests/
├── test_strategy.py
├── test_decorator.py
└── test_adapter.py

---

# Parte 1 — Strategy Pattern

Se implementó PricingService junto con múltiples estrategias:
- RegularPricingStrategy
- VipPricingStrategy
- EmployeePricingStrategy

Cada estrategia encapsuló un algoritmo distinto de cálculo de precios.

Esto evitó:
- if/elif complejos,
- alto acoplamiento,
- modificación constante del servicio.

---

# Objetivo del Strategy Pattern

El patrón permitió desacoplar:
- comportamiento,
- algoritmos,
- reglas negocio.

Conceptualmente:

Service -> Replaceable Strategy

Esto facilitó:
- agregar nuevos descuentos,
- reutilizar algoritmos,
- extender comportamiento sin romper código existente.

---

# Protocols y Strategy

Las estrategias implementaron PricingStrategyProtocol utilizando typing.Protocol.

Esto permitió:
- typing estructural,
- desacoplamiento,
- inyección flexible,
- diseño pythonic.

---

# Parte 2 — Decorator Pattern

Posteriormente se implementó un decorador de caché:

@simple_cache

El objetivo fue agregar comportamiento adicional sin modificar la lógica original.

El decorator encapsuló:
- almacenamiento cacheado,
- reutilización resultados,
- wrapping funcional.

---

# Objetivo del Decorator Pattern

El patrón permitió:
- extender comportamiento dinámicamente,
- reutilizar lógica transversal,
- evitar modificar funciones originales.

Conceptualmente:

Function -> Wrapped Behavior

---

# Parte 3 — Adapter Pattern

Posteriormente se implementó PaymentAdapter para integrar un proveedor externo incompatible.

El proveedor externo utilizaba:

make_payment(value: float)

mientras que el sistema interno requería:

pay(amount: Decimal)

---

# Objetivo del Adapter Pattern

El adapter permitió:
- traducir interfaces incompatibles,
- desacoplar SDKs externos,
- proteger dominio interno,
- mantener contratos estables.

Conceptualmente:

Internal System -> Adapter -> External Provider

---

# Protocols y Adapter

Se implementó PaymentProtocol como contrato interno.

El servicio PaymentService dependió exclusivamente del protocolo y no del proveedor externo.

Esto integró:
- Adapter Pattern,
- Dependency Inversion Principle,
- Protocols,
- desacoplamiento.

---

# Parte 4 — Testing con pytest

Finalmente se implementaron pruebas automatizadas utilizando pytest.

Se validó:
- cálculo correcto de estrategias,
- reutilización de caché,
- integración correcta del adapter.

Los tests demostraron que:
- los patrones quedaron desacoplados,
- las piezas fueron fácilmente testeables,
- el diseño favoreció aislamiento.

---

# Relación con SOLID

El laboratorio permitió observar cómo múltiples patrones complementan principios SOLID.

| Patrón | Relación SOLID |
|---|---|
| Strategy | OCP / DIP |
| Decorator | OCP |
| Adapter | DIP / ISP |

---

# Conceptos aprendidos

Durante el laboratorio se consolidaron conocimientos importantes:

- Strategy Pattern
- Decorator Pattern
- Adapter Pattern
- dependency injection
- Protocols
- structural typing
- closures
- decorators
- desacoplamiento
- extensibilidad
- testing desacoplado

---

# Antipatrones identificados

También se discutieron señales comunes de refactor:

- if/elif gigantes
- alto acoplamiento
- lógica transversal duplicada
- dependencia directa de SDKs externos

Los patrones implementados ayudaron a reducir estos problemas.

---

# Conclusión

El laboratorio permitió comprender que los patrones de diseño son herramientas prácticas para resolver problemas recurrentes de arquitectura y mantenibilidad.

La combinación de:
- Protocols,
- decorators,
- adapters,
- strategies,

produjo una solución:
- extensible,
- desacoplada,
- testeable,
- mantenible.
