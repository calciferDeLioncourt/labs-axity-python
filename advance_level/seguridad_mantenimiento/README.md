# Módulo: Seguridad y Mantenimiento

## Introducción

En este módulo se trabajó sobre el proyecto `proyecto_final` con el objetivo de fortalecer la seguridad, mejorar la configuración del proyecto y reducir riesgos asociados a dependencias y contenedores.

La implementación se enfocó en:

- centralizar configuración,
- proteger secretos,
- auditar dependencias,
- aplicar compatibilidad PEP 440,
- endurecer el contenedor Docker.

---

# Objetivos del módulo

## Objetivo 1
### Proteger secretos y reducir superficie de riesgo

Este objetivo se cumplió mediante:

- uso de pydantic-settings,
- variables de entorno,
- exclusión de secretos del repositorio,
- contenedores Docker sin root.

---

## Objetivo 2
### Mantener dependencias seguras y actualizadas

Este objetivo se cumplió mediante:

- auditoría con pip-audit,
- escaneo con safety,
- corrección de compatibilidad PEP 440,
- actualización de restricciones Python.

---

# Configuración centralizada

Se instaló:

```bash
poetry add pydantic-settings
```

y se creó:

```text
src/proyecto_final/core/settings.py
```

utilizando:

```python
BaseSettings
```

---

# Variables de entorno

Se creó:

```text
.env
```

en la raíz del proyecto.

Ejemplo:

```env
JWT_SECRET_KEY=change-me
DATABASE_URL=sqlite+aiosqlite:///./data/orders.db
```

---

# Git ignore

Se agregó:

```text
.env
```

a:

```text
.gitignore
```

---

# Compatibilidad PEP 440

Inicialmente:

```toml
requires-python = ">=3.14"
```

Se corrigió a:

```toml
requires-python = ">=3.14,<4.0"
```

para evitar incompatibilidades con librerías que requieren:

```text
<4.0
```

---

# Auditoría con pip-audit

Instalación:

```bash
poetry add --group dev pip-audit
```

Ejecución:

```bash
poetry run pip-audit
```

Resultado:

```text
No known vulnerabilities found
```

---

# Auditoría con safety

Instalación:

```bash
poetry add --group dev safety
```

Ejecución:

```bash
poetry run safety scan
```

Resultado:

```text
0 security issues found
```

---

# Docker hardening

Se actualizó el Dockerfile para evitar ejecución como root.

---

# Usuario no-root

```dockerfile
RUN addgroup --system appgroup && adduser --system appuser --ingroup appgroup
```

---

# Permisos mínimos

```dockerfile
RUN chown -R appuser:appgroup /app
```

---

# Runtime no-root

```dockerfile
USER appuser
```

---

# Resultado

El contenedor ahora:

- no corre como root,
- usa permisos mínimos,
- reduce superficie de ataque.

---

# Comandos utilizados

## Instalar pydantic-settings

```bash
poetry add pydantic-settings
```

## Instalar pip-audit

```bash
poetry add --group dev pip-audit
```

## Ejecutar pip-audit

```bash
poetry run pip-audit
```

## Instalar safety

```bash
poetry add --group dev safety
```

## Ejecutar safety

```bash
poetry run safety scan
```

## Rebuild Docker

```bash
docker build -t proyecto_final .
```

## Ejecutar contenedor

```bash
docker run -p 8000:8000 proyecto_final
```

---

# Conceptos aplicados

Durante este módulo se trabajó con:

- gestión de secretos,
- configuración desacoplada,
- auditoría de dependencias,
- compatibilidad Python,
- hardening Docker,
- runtime seguro,
- permisos mínimos.

---

# Conclusión

Este módulo permitió fortalecer la seguridad general del proyecto tanto a nivel de configuración como de runtime y dependencias.

Los principales aprendizajes incluyen:

- centralización de configuración,
- manejo seguro de secretos,
- auditoría de vulnerabilidades,
- compatibilidad PEP 440,
- hardening de contenedores,
- ejecución Docker sin root.

La solución final representa una aproximación profesional a prácticas modernas de seguridad y mantenimiento en aplicaciones Python.
