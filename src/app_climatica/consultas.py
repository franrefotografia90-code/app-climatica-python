"""Funciones de consulta de registros climáticos.

Este módulo contiene lógica de búsqueda independiente de la interfaz y del
sistema de almacenamiento.
"""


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
