from datetime import datetime


def validar_fecha(fecha: str) -> tuple[bool, str]:
    """Comprueba que la fecha tiene formato AAAA-MM-DD y es válida."""

    try:
        datetime.strptime(fecha, "%Y-%m-%d")
        return True, "Fecha válida"
    except ValueError:
        return False, "La fecha debe tener formato AAAA-MM-DD y ser válida"


def validar_zona(zona: str) -> tuple[bool, str]:
    """Comprueba que la zona no esté vacía ni contenga solo espacios."""

    if not zona.strip():
        return False, "La zona no puede estar vacía"

    return True, "Zona válida"