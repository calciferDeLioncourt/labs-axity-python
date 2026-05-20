import json
import re
from typing import Any, Dict, List
import complements

dataDefault = [
    {"nombre": "Alberto", "edad": 20, "activo": True},
    {"nombre": "Eduardo", "edad": 15, "activo": False},
    {"nombre": "María", "edad": 30, "activo": True},
]


def cargar_usuarios(file: str) -> List[Dict[str, Any]]:
    """Carga usuarios desde un archivo JSON o usa datos por defecto."""
    try:
        with open("./src/" + file, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
            print("✅ Archivo cargado correctamente")
            return datos

    except FileNotFoundError:
        print("⚠️ Archivo no encontrado. Usando datos por defecto.")

        return dataDefault

    except json.JSONDecodeError:
        print("❌ Error: JSON inválido")
        return []


def nombre_valido(nombre: str) -> bool:
    patron = r"^[A-Za-zÁÉÍÓÚáéíóúñÑ ]+$"
    return re.match(patron, nombre) is not None


def validar_usuario(usuario: Dict[str, Any]) -> bool:
    """Valida que el usuario tenga estructura correcta."""

    if not isinstance(usuario, dict):
        return False

    nombre = usuario.get("nombre")
    edad = usuario.get("edad")
    activo = usuario.get("activo")

    if not isinstance(nombre, str) or not nombre_valido(nombre):
        return False

    if not isinstance(edad, int):
        return False

    if not isinstance(activo, bool):
        return False

    return True


def filtrar_usuarios_validos(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Filtra solo usuarios válidos."""

    usuarios_validos = []

    for usuario in data:
        es_valido = validar_usuario(usuario)

        if es_valido:
            usuarios_validos.append(usuario)

    return usuarios_validos


def obtener_mayores_activos(data: List[Dict[str, Any]]) -> List[str]:
    """Obtiene nombres de usuarios mayores de edad y activos."""

    resultado = []

    for usuario in data:
        edad = usuario.get("edad")
        activo = usuario.get("activo")

        if edad >= 18 and activo:
            nombre = usuario.get("nombre")
            resultado.append(nombre)

    return resultado


def resumen(data: List[Dict[str, Any]]) -> None:
    """Muestra un resumen de usuarios totales y activos."""
    total = len(data)
    activos = 0

    for usuario in data:
        if usuario.get("activo"):
            activos += 1

    print(f"📊 Total usuarios: {total}")
    print(f"🟢 Activos: {activos}")


def clasificar_usuario(usuario: Dict[str, Any]) -> str:
    """Clasifica al usuario según edad y estado activo usando match-case."""
    match usuario:
        case {"edad": edad, "activo": True} if edad >= 18:
            return "adulto_activo"

        case {"edad": edad, "activo": False} if edad >= 18:
            return "adulto_inactivo"

        case {"edad": edad} if edad < 18:
            return "menor"

        case _:
            return "desconocido"


def main():
    ruta_archivo = "users.json"

    usuarios = cargar_usuarios(ruta_archivo)

    if len(usuarios) == 0:
        print("⚠️ No hay datos para procesar")
        return

    usuarios_validos = filtrar_usuarios_validos(usuarios)

    if len(usuarios_validos) == 0:
        print("❌ No hay usuarios válidos")
        return

    resumen(usuarios_validos)

    mayores_activos = obtener_mayores_activos(usuarios_validos)

    print("\n👥 Usuarios activos mayores de edad:")

    for nombre in mayores_activos:
        print(f"- {nombre}")

    print("\n📊 Clasificación de usuarios:")

    for usuario in usuarios_validos:
        categoria = clasificar_usuario(usuario)
        nombre = usuario.get("nombre")
        print(f"{nombre}: {categoria}")

    # complements.ejercicios()

if __name__ == "__main__":
    main()
