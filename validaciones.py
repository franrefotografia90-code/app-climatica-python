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

    # Los enteros de Python tienen precisión arbitraria; comprobar finitud
    # solo en float evita OverflowError con enteros extremadamente grandes.
    if isinstance(valor, float) and not math.isfinite(valor):
        return False, f"El campo {nombre_campo} debe ser un número válido"

    if maximo is None:
        if valor < minimo:
            return False, f"El campo {nombre_campo} debe ser mayor o igual a {minimo:g}"
    elif not minimo <= valor <= maximo:
        return False, f"El campo {nombre_campo} debe estar entre {minimo:g} y {maximo:g}"

    return True, f"Campo {nombre_campo} válido"


def validar_registro(registro: dict) -> tuple[bool, str]:
    """Valida estructura, fecha, zona y mediciones; devuelve el primer error.

    El diccionario debe contener exactamente las seis claves del contrato.
    Orden: estructura, claves, fecha, zona, temperatura, humedad, viento y
    lluvia. No modifica ni persiste el registro.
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
    claves_recibidas = set(registro)
    claves_esperadas = set(campos)

    faltantes = [campo for campo in campos if campo not in registro]
    if faltantes:
        return False, f"Falta el campo obligatorio: {faltantes[0]}"

    extras = [campo for campo in registro if campo not in claves_esperadas]
    if extras:
        return False, f"El registro contiene un campo no permitido: {extras[0]}"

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
