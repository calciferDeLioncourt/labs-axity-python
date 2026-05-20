# Ejercicio: Procesamiento de Usuarios

Este proyecto contiene un programa en Python que realiza diversas operaciones relacionadas con el procesamiento de usuarios. A continuación, se describen los detalles del ejercicio y las funcionalidades implementadas.

## Archivos principales

- **main.py**: Contiene el código principal del programa.
- **users.json**: Archivo JSON opcional que puede contener datos de usuarios para ser procesados.

## Descripción del programa

El programa realiza las siguientes operaciones:

1. **Carga de usuarios**:
   - Intenta cargar usuarios desde un archivo JSON (`users.json`).
   - Si el archivo no existe o contiene datos inválidos, utiliza un conjunto de datos por defecto.

2. **Validación de usuarios**:
   - Verifica que cada usuario tenga la estructura correcta:
     - `nombre`: Cadena de texto válida.
     - `edad`: Número entero.
     - `activo`: Valor booleano.

3. **Filtrado de usuarios válidos**:
   - Filtra los usuarios que cumplen con los criterios de validación.

4. **Obtención de mayores de edad activos**:
   - Genera una lista con los nombres de los usuarios que son mayores de edad (edad >= 18) y están activos.

5. **Resumen de usuarios**:
   - Muestra el total de usuarios válidos y cuántos de ellos están activos.

6. **Clasificación de usuarios**:
   - Clasifica a los usuarios en las siguientes categorías:
     - `adulto_activo`: Mayor de edad y activo.
     - `adulto_inactivo`: Mayor de edad e inactivo.
     - `menor`: Menor de edad.
     - `desconocido`: No cumple con los criterios.

## Ejecución del programa

Para ejecutar el programa, asegúrate de tener Python instalado y ejecuta el siguiente comando en la terminal:

```bash
poetry run python main.py
```

## Ejemplo de salida

```plaintext
✅ Archivo cargado correctamente
📊 Total usuarios: 3
🟢 Activos: 2

👥 Usuarios activos mayores de edad:
- Alberto
- María

📊 Clasificación de usuarios:
Alberto: adulto_activo
Eduardo: menor
María: adulto_activo
```