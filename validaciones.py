from datetime import datetime
import math
import re


def validar_fecha(fecha: str) -> tuple[bool, str]:
    """Comprueba el formato AAAA-MM-DD y que la fecha exista."""
    if not isinstance(fecha, str):
        return False, "La fecha debe ser una cadena de texto"

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fecha):
        return False, "La fecha debe tener formato AAAA-MM-DD y ser válida"

    try:
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        return False, "La fecha debe tener formato AAAA-MM-DD y ser válida"

    return True, "Fecha válida"


def validar_zona(zona: str) -> tuple[bool, str]:
    """Comprueba que la zona sea texto y no esté vacía."""
    if not isinstance(zona, str):
        return False, "La zona debe ser una cadena de texto"

    if not zona.strip():
        return False, "La zona no puede estar vacía"

    return True, "Zona válida"


def _validar_numero(valor, nombre_campo: str, minimo: float, maximo=None):
    """Valida un número real finito y sus límites."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        return False, f"El campo {nombre_campo} debe ser un número"

    if not math.isfinite(valor):
        return False, f"El campo {nombre_campo} debe ser un número válido"

    if maximo is None:
        if valor < minimo:
            return False, f"El campo {nombre_campo} debe ser mayor o igual a {minimo:g}"
    elif not minimo <= valor <= maximo:
        return False, f"El campo {nombre_campo} debe estar entre {minimo:g} y {maximo:g}"

    return True, f"Campo {nombre_campo} válido"


def validar_registro(registro: dict) -> tuple[bool, str]:
    """Valida estructura, fecha, zona y mediciones; devuelve el primer error.

    Orden: estructura, campos obligatorios, fecha, zona, temperatura,
    humedad, viento y lluvia. No modifica ni guarda el registro.
    """
    if not isinstance(registro, dict):
        return False, "El registro debe ser un diccionario"

    campos = (
        "fecha",
        "zona",
        "temperatura",
        "humedad",
        "viento",
        "lluvia",
    )

    for campo in campos:
        if campo not in registro:
            return False, f"Falta el campo obligatorio: {campo}"

    valida, mensaje = validar_fecha(registro["fecha"])
    if not valida:
        return False, mensaje

    valida, mensaje = validar_zona(registro["zona"])
    if not valida:
        return False, mensaje

    mediciones = (
        ("temperatura", -20, 50),
        ("humedad", 0, 100),
        ("viento", 0, 150),
        ("lluvia", 0, None),
    )

    for campo, minimo, maximo in mediciones:
        valida, mensaje = _validar_numero(
            registro[campo], campo, minimo, maximo
        )
        if not valida:
            return False, mensaje

    return True, "Registro válido"
