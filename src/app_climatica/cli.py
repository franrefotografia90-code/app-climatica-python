"""Punto de entrada y menú principal de la aplicación climática."""

import math
from pathlib import Path

from .almacenamiento import (
    AlmacenamientoError,
    cargar_registros,
    existe_registro,
    guardar_registros,
)
from .validaciones import validar_fecha, validar_zona, validar_registro


# La ruta no depende del directorio desde el que se lance Python.
RUTA_REGISTROS = Path(__file__).resolve().parents[2] / "data" / "registros.json"


def mostrar_menu():
    """Muestra las opciones principales disponibles en la aplicación."""
    print("\n=== APP CLIMÁTICA ===")
    print("1. Registrar datos climáticos")
    print("2. Consultar registros por zona")
    print("3. Salir")


def _solicitar_campo_no_vacio(prompt, nombre_campo):
    """Solicita texto y valida la fecha o la zona inmediatamente."""
    while True:
        valor = input(prompt).strip()

        if not valor:
            print(
                f"El campo {nombre_campo} no puede estar vacío. "
                "Inténtalo de nuevo."
            )
            continue

        if nombre_campo == "fecha":
            valida, mensaje = validar_fecha(valor)
            if not valida:
                print(mensaje)
                continue

        if nombre_campo == "zona":
            valida, mensaje = validar_zona(valor)
            if not valida:
                print(mensaje)
                continue

        return valor


def _solicitar_numero(prompt, nombre_campo):
    """Solicita una medición numérica, aceptando coma o punto decimal."""
    while True:
        valor = input(prompt).strip()
        if not valor:
            print(
                f"El campo {nombre_campo} no puede estar vacío. "
                "Inténtalo de nuevo."
            )
            continue

        try:
            numero = float(valor.replace(",", "."))
        except ValueError:
            print(
                f"El campo {nombre_campo} debe ser un número. "
                "Inténtalo de nuevo."
            )
            continue

        if not math.isfinite(numero):
            print(
                f"El campo {nombre_campo} debe ser un número válido. "
                "Inténtalo de nuevo."
            )
            continue

        return numero


def solicitar_registro() -> dict:
    """Solicita los seis campos y devuelve solo un registro válido."""
    print("Registro seleccionado. Introduce los datos climáticos:")
    while True:
        registro = {
            "fecha": _solicitar_campo_no_vacio("Fecha (AAAA-MM-DD): ", "fecha"),
            "zona": _solicitar_campo_no_vacio("Zona: ", "zona"),
            "temperatura": _solicitar_numero("Temperatura (°C): ", "temperatura"),
            "humedad": _solicitar_numero("Humedad (%): ", "humedad"),
            "viento": _solicitar_numero("Viento (km/h): ", "viento"),
            "lluvia": _solicitar_numero("Lluvia (mm): ", "lluvia"),
        }

        valida, mensaje = validar_registro(registro)
        if valida:
            return registro

        print(mensaje)
        print(
            "El registro no es válido. Vuelve a introducir los seis campos "
            "para corregirlo."
        )


def registrar_datos(ruta=None):
    """Valida, comprueba duplicados y persiste un registro climático.

    Args:
        ruta: Ruta opcional del JSON. Si no se indica, usa el archivo de datos
            del proyecto. El parámetro permite aislar las pruebas con tmp_path.

    Returns:
        dict | None: El registro guardado, o None si hubo duplicado o error.
    """
    registro = solicitar_registro()
    print("Registro válido.")

    ruta_datos = ruta if ruta is not None else RUTA_REGISTROS

    try:
        registros = cargar_registros(ruta_datos)
    except AlmacenamientoError as error:
        print(f"No se pudieron cargar los registros. No se ha guardado nada: {error}")
        return None

    if existe_registro(registros, registro["fecha"], registro["zona"]):
        print(
            "Registro duplicado: ya existe una observación para esa fecha y "
            "zona. No se ha guardado ningún duplicado."
        )
        return None

    registros.append(registro)
    guardado, mensaje = guardar_registros(registros, ruta_datos)

    if not guardado:
        print(f"No se pudo guardar el registro: {mensaje}")
        return None

    print("Registro guardado correctamente.")
    return registro


def consultar_por_zona():
    """Punto de entrada del flujo de consulta (se completará en Sprint 2)."""
    print(
        "Consulta por zona seleccionada. "
        "Esta funcionalidad se incorporará en el Sprint 2."
    )


def ejecutar_opcion(opcion):
    """Ejecuta la opción seleccionada.

    Devuelve False cuando se solicita salir y True en cualquier otro caso,
    para mantener activo el menú.
    """
    if opcion == "1":
        registrar_datos()
    elif opcion == "2":
        consultar_por_zona()
    elif opcion == "3":
        print("Saliendo de la aplicación. ¡Hasta pronto!")
        return False
    else:
        print("Opción no válida. Selecciona 1, 2 o 3.")

    return True


def main():
    """Inicia el menú y permite navegar hasta que el usuario salga."""
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if not ejecutar_opcion(opcion):
            break


if __name__ == "__main__":
    main()
