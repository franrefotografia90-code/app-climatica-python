"""Preparación de gráficos de evolución para la terminal.

Los gráficos se generan con caracteres Unicode, sin dependencias adicionales.
Cada punto representa un registro real; no se interpolan días sin observaciones.
"""

from datetime import date


_NIVELES = "▁▂▃▄▅▆▇█"
_VARIABLES = (
    ("Temperatura", "temperatura", "°C"),
    ("Humedad", "humedad", "%"),
    ("Viento", "viento", "km/h"),
    ("Precipitaciones", "lluvia", "mm"),
)


def _crear_sparkline(valores: list[float]) -> str:
    """Convierte una secuencia numérica en una línea de bloques Unicode."""
    if not valores:
        return ""

    minimo = min(valores)
    maximo = max(valores)
    if minimo == maximo:
        nivel = _NIVELES[len(_NIVELES) // 2]
        return nivel * len(valores)

    amplitud = maximo - minimo
    resultado = []
    for valor in valores:
        indice = round((valor - minimo) / amplitud * (len(_NIVELES) - 1))
        resultado.append(_NIVELES[indice])
    return "".join(resultado)


def preparar_graficos(registros: list[dict]) -> list[dict]:
    """Prepara las cuatro series cronológicas para su presentación.

    Se espera recibir registros de una única zona ya filtrados por periodo.
    Las fechas se ordenan cronológicamente y cada punto conserva su fecha real.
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
            "sparkline": _crear_sparkline(valores),
            "minimo": min(valores),
            "maximo": max(valores),
        })

    return graficos
