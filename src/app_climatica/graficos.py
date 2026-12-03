"""Preparación de series temporales para los gráficos de terminal."""

_VARIABLES = (
    ("Temperatura", "temperatura", "°C"),
    ("Humedad", "humedad", "%"),
    ("Viento", "viento", "km/h"),
    ("Precipitaciones", "lluvia", "mm"),
)


def preparar_graficos(registros: list[dict]) -> list[dict]:
    """Prepara cuatro series cronológicas para su representación con Plotext.

    Se espera recibir registros de una única zona filtrados por periodo.
    Cada punto corresponde a una observación real; no se interpolan fechas.
    """
    ordenados = sorted(registros, key=lambda registro: registro["fecha"])
    fechas = [registro["fecha"] for registro in ordenados]
    graficos = []

    for titulo, campo, unidad in _VARIABLES:
        valores = [registro[campo] for registro in ordenados]
        if not valores:
            continue
        graficos.append({
            "titulo": titulo,
            "campo": campo,
            "unidad": unidad,
            "fechas": fechas.copy(),
            "valores": valores,
            "minimo": min(valores),
            "maximo": max(valores),
        })

    return graficos
