"""Punto de entrada y menú principal de la aplicación climática."""

import math
import logging
from datetime import date
from pathlib import Path

from .almacenamiento import (
    AlmacenamientoError,
    cargar_registros,
    existe_registro,
    guardar_registros,
)
from .alertas import calcular_alertas
from .estadisticas import calcular_resumen_por_zona
from .graficos import preparar_graficos
from .consultas import filtrar_por_zona, filtrar_por_periodo_emergencias
from .validaciones import validar_fecha, validar_zona, validar_registro
from .logging_config import configurar_logging
from . import visual


RUTA_REGISTROS = Path(__file__).resolve().parents[2] / "data" / "registros.json"

logger = logging.getLogger(__name__)


def mostrar_menu():
    visual.mostrar_cabecera()
    visual.mostrar_menu()


def _solicitar_campo_no_vacio(prompt, nombre_campo):
    while True:
        valor = visual.solicitar_texto(prompt)

        if not valor:
            visual.mensaje_error(
                f"El campo {nombre_campo} no puede estar vacío. Inténtalo de nuevo."
            )
            continue

        if nombre_campo == "fecha":
            valida, mensaje = validar_fecha(valor)

            if not valida:
                visual.mensaje_error(mensaje)
                continue

        if nombre_campo == "zona":
            valida, mensaje = validar_zona(valor)

            if not valida:
                visual.mensaje_error(mensaje)
                continue

        return valor


def _solicitar_numero(prompt, nombre_campo):
    while True:
        valor = visual.solicitar_numero(prompt)

        if not valor:
            visual.mensaje_error(
                f"El campo {nombre_campo} no puede estar vacío. Inténtalo de nuevo."
            )
            continue

        try:
            numero = float(valor.replace(",", "."))
        except ValueError:
            visual.mensaje_error(
                f"El campo {nombre_campo} debe ser un número. Inténtalo de nuevo."
            )
            continue

        if not math.isfinite(numero):
            visual.mensaje_error(
                f"El campo {nombre_campo} debe ser un número válido. Inténtalo de nuevo."
            )
            continue

        return numero


def solicitar_registro() -> dict:
    visual.mensaje_info("Introduce los datos climáticos:")

    while True:
        registro = {
            "fecha": _solicitar_campo_no_vacio(
                "Fecha (AAAA-MM-DD):",
                "fecha"
            ),
            "zona": _solicitar_campo_no_vacio(
                "Zona:",
                "zona"
            ),
            "temperatura": _solicitar_numero(
                "Temperatura (°C):",
                "temperatura"
            ),
            "humedad": _solicitar_numero(
                "Humedad (%):",
                "humedad"
            ),
            "viento": _solicitar_numero(
                "Viento (km/h):",
                "viento"
            ),
            "lluvia": _solicitar_numero(
                "Lluvia (mm):",
                "lluvia"
            ),
        }

        valida, mensaje = validar_registro(registro)

        if valida:
            return registro

        visual.mensaje_error(mensaje)
        visual.mensaje_info(
            "El registro no es válido. "
            "Vuelve a introducir los seis campos para corregirlo."
        )


def registrar_datos(ruta=None):
    registro = solicitar_registro()

    visual.mensaje_exito("Registro válido.")

    ruta_datos = ruta if ruta is not None else RUTA_REGISTROS

    try:
        registros = cargar_registros(ruta_datos)

    except AlmacenamientoError as error:
        logger.error("Error al cargar los registros: %s", error)

        visual.mensaje_error(
            f"No se pudieron cargar los registros. "
            f"No se ha guardado nada: {error}"
        )
        return None

    if existe_registro(
        registros,
        registro["fecha"],
        registro["zona"]
    ):
        visual.mensaje_error(
            "Registro duplicado: ya existe una observación "
            "para esa fecha y zona. No se ha guardado ningún duplicado."
        )
        return None

    registros.append(registro)

    guardado, mensaje = guardar_registros(
        registros,
        ruta_datos
    )

    if not guardado:
        logger.error("Error al guardar el registro: %s", mensaje)

        visual.mensaje_error(
            f"No se pudo guardar el registro: {mensaje}"
        )
        return None

    visual.mensaje_exito("Registro guardado correctamente.")
    visual.mostrar_registro(registro)
    visual.mostrar_alertas(calcular_alertas(registro))

    return registro


def consultar_por_zona():
    while True:
        zona = visual.solicitar_texto(
            "Introduce la zona que deseas consultar:"
        )

        valida, mensaje = validar_zona(zona)

        if valida:
            break

        visual.mensaje_error(mensaje)

    try:
        registros = cargar_registros(RUTA_REGISTROS)

    except AlmacenamientoError as error:
        logger.error("Error al consultar los registros: %s", error)

        visual.mensaje_error(
            f"No se pudieron consultar los registros: {error}"
        )
        return None

    resultados = filtrar_por_zona(registros, zona)

    if not resultados:
        visual.mensaje_info(
            f"No se encontraron registros para la zona '{zona.strip()}'."
        )
        return []

    visual.mensaje_info(
        f"Consulta por zona seleccionada: {zona.strip()}. "
        f"Se encontraron {len(resultados)} registro(s)."
    )

    visual.mostrar_registros(resultados)

    return resultados


def consultar_emergencias_activas(ruta=None, fecha_referencia=None):
    """Muestra alertas de los registros de hoy y del día anterior."""
    ruta_datos = ruta if ruta is not None else RUTA_REGISTROS
    try:
        registros = cargar_registros(ruta_datos)
    except AlmacenamientoError as error:
        logger.error("Error al consultar emergencias activas: %s", error)
        visual.mensaje_error(f"No se pudieron consultar las emergencias: {error}")
        return None

    registros_periodo = filtrar_por_periodo_emergencias(
        registros, fecha_referencia or date.today()
    )
    if not registros_periodo:
        visual.mensaje_info(
            "No hay datos disponibles para hoy ni para el día anterior."
        )
        return []

    emergencias = [
        (registro, calcular_alertas(registro))
        for registro in registros_periodo
    ]
    emergencias = [elemento for elemento in emergencias if elemento[1]]

    if not emergencias:
        visual.mensaje_info(
            "No se han detectado emergencias activas en los registros del periodo."
        )
        return []

    visual.mostrar_emergencias(emergencias)
    return emergencias



def consultar_informe_estadistico(ruta=None, fecha_referencia=None):
    """Genera gráficos e informe estadístico para una zona concreta."""
    zona = visual.solicitar_texto(
        "Introduce la zona que deseas analizar:"
    )
    valida, mensaje = validar_zona(zona)
    if not valida:
        visual.mensaje_error(mensaje)
        return None

    ruta_datos = ruta if ruta is not None else RUTA_REGISTROS
    try:
        registros = cargar_registros(ruta_datos)
    except AlmacenamientoError as error:
        logger.error("Error al cargar registros para el informe: %s", error)
        visual.mensaje_error(
            f"No se pudo generar el informe estadístico: {error}"
        )
        return None

    resumen = calcular_resumen_por_zona(
        registros,
        zona,
        fecha_referencia or date.today(),
    )
    if resumen is None:
        visual.mensaje_info(
            f"No hay registros para la zona '{zona.strip()}' "
            "durante los últimos 30 días."
        )
        return None

    graficos = preparar_graficos(resumen["registros"])
    visual.mostrar_graficos(graficos, resumen["zona"])
    visual.mostrar_resumen_estadistico(resumen)
    return resumen


def ejecutar_opcion(opcion):
    if opcion == "1":
        registrar_datos()

    elif opcion == "2":
        consultar_por_zona()

    elif opcion == "3":
        consultar_emergencias_activas()

    elif opcion == "4":
        consultar_informe_estadistico()

    elif opcion == "5":
        visual.mensaje_info(
            "Saliendo de la aplicación. ¡Hasta pronto!"
        )
        return False

    else:
        visual.mensaje_error(
            "Opción no válida. Selecciona 1, 2, 3, 4 o 5."
        )

    return True


def main():
    configurar_logging()

    while True:
        mostrar_menu()

        opcion = visual.solicitar_opcion()

        if not ejecutar_opcion(opcion):
            break


if __name__ == "__main__":
    main()
