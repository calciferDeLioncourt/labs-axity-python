import time
from typing import Any, Generator, List

# =========================================================
# 🔁 DECORADOR DE REINTENTOS
# =========================================================


def retry(intentos: int = 3, delay: int = 1):
    """
    Decorador que reintenta una función si falla.
    """

    def decorador(func):

        def wrapper(*args, **kwargs):
            intento_actual = 0

            while intento_actual < intentos:
                try:
                    resultado = func(*args, **kwargs)
                    return resultado

                except Exception as error:
                    intento_actual += 1

                    print(f"❌ Intento {intento_actual} falló: {error}")

                    if intento_actual < intentos:
                        # Cálculo del tiempo de espera con backoff exponencial
                        espera = delay * (2 ** (intento_actual - 1))

                        print(f"⏳ Esperando {espera} segundos antes de reintentar...")

                        time.sleep(espera)
                    else:
                        print("💥 Se alcanzó el número máximo de intentos")
                        # Si se alcanzan los intentos máximos, se vuelve a lanzar la excepción para que el llamador pueda manejarla
                        raise

        return wrapper

    return decorador


# =========================================================
# 📦 GENERADOR POR LOTES
# =========================================================


def dividir_en_lotes(
    datos: List[Any], tamaño_lote: int
) -> Generator[List[Any], None, None]:
    """
    Divide una lista en lotes de tamaño fijo.
    """

    indice = 0

    while indice < len(datos):
        lote = datos[indice : indice + tamaño_lote]
        # yield devuelve el lote actual y pausa la función hasta la próxima llamada
        yield lote
        indice += tamaño_lote


# =========================================================
# ⏱️ CONTEXT MANAGER (TEMPORIZADOR)
# =========================================================


class Temporizador:
    """
    Mide el tiempo de ejecución de un bloque de código.
    """

    def __enter__(self):
        self.inicio = time.time()
        print("⏱️ Inicio del proceso...")
        return self

    def __exit__(self, tipo_error, valor_error, traceback):
        fin = time.time()
        duracion = fin - self.inicio
        print(f"⏱️ Tiempo total: {duracion:.2f} segundos")


# =========================================================
# 🔧 FUNCIÓN DE PROCESAMIENTO (SIMULA FALLAS)
# =========================================================


@retry(intentos=3, delay=1)
def procesar_lote(lote: List[int]) -> bool:
    """
    Procesa un lote de datos.
    Simula un error en ciertos casos.
    """

    print(f"Procesando lote: {lote}")

    # Simulación de error
    if len(lote) == 3:
        raise ValueError("Error simulado en lote")

    print("✅ Lote procesado correctamente")
    return True


def main():

    datos = list(range(10))

    print("📦 Datos originales:")
    print(datos)

    print("\n📊 Procesamiento por lotes:\n")

    # Medimos el tiempo total del procesamiento por lotes
    with Temporizador():

        # Procesamos los datos en lotes de 3 elementos
        for lote in dividir_en_lotes(datos, 3):

            try:
                # Procesamos cada lote con reintentos en caso de error
                procesar_lote(lote)

            except Exception:
                print("⚠️ Se omitió un lote debido a error\n")


if __name__ == "__main__":
    main()
