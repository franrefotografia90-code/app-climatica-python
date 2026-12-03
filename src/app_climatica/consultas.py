"""Funciones de consulta de registros climáticos.

Este módulo contiene lógica de búsqueda independiente de la interfaz y del
sistema de almacenamiento.
"""

from datetime import date, timedelta


def filtrar_por_zona(registros: list[dict], zona: str) -> list[dict]:
    """Devuelve los registros cuya zona coincide con la zona solicitada.

    La comparación ignora mayúsculas, minúsculas y espacios exteriores.
    La función no modifica la colección recibida ni los diccionarios que
    contiene.

    Args:
        registros: Colección de registros climáticos ya cargados.
        zona: Nombre de la zona que se desea consultar.

    Returns:
        Una nueva lista con los registros coincidentes. Si la zona no es
        válida o no hay coincidencias, devuelve una lista vacía.
    """
    if not isinstance(zona, str) or not zona.strip():
        return []

    zona_buscada = zona.strip().casefold()
    resultados = []

    for registro in registros:
        if not isinstance(registro, dict):
            continue

        zona_registro = registro.get("zona")
        if not isinstance(zona_registro, str):
            continue

        if zona_registro.strip().casefold() == zona_buscada:
            resultados.append(registro)

    return resultados


def filtrar_por_periodo_emergencias(
    registros: list[dict], fecha_referencia: date | None = None
) -> list[dict]:
    """Selecciona registros de hoy y del día natural anterior.

    Las fechas se interpretan en formato ISO (AAAA-MM-DD), igual que en los
    registros de la aplicación. La fecha de referencia predeterminada es la
    fecha local del sistema.
    """
    hoy = fecha_referencia or date.today()
    fechas_incluidas = {hoy, hoy - timedelta(days=1)}
    resultados = []

    for registro in registros:
        if not isinstance(registro, dict):
            continue
        try:
            fecha_registro = date.fromisoformat(registro.get("fecha", ""))
        except (TypeError, ValueError):
            continue
        if fecha_registro in fechas_incluidas:
            resultados.append(registro)

    return resultados
