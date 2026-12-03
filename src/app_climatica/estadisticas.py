"""Cálculo del informe estadístico climático por zona."""

from datetime import date, timedelta
from statistics import mean

from .alertas import calcular_alertas


def calcular_resumen_por_zona(
    registros: list[dict],
    zona: str,
    fecha_referencia: date | None = None,
) -> dict | None:
    """Calcula el resumen de una zona para los últimos 30 días naturales.

    Incluye desde la fecha de referencia menos 29 días hasta la fecha de
    referencia, ambos extremos incluidos. Los registros futuros, anteriores
    al periodo y pertenecientes a otras zonas se excluyen.

    Devuelve None cuando no existen observaciones válidas para esa zona
    durante el periodo. No modifica la lista ni los diccionarios recibidos.
    """
    if not isinstance(zona, str) or not zona.strip():
        return None

    if fecha_referencia is None:
        fecha_referencia = date.today()
    if not isinstance(fecha_referencia, date):
        raise TypeError("fecha_referencia debe ser un objeto datetime.date")

    fecha_inicio = fecha_referencia - timedelta(days=29)
    zona_buscada = zona.strip().casefold()
    seleccionados = []

    for registro in registros:
        if not isinstance(registro, dict):
            continue

        zona_registro = registro.get("zona")
        if not isinstance(zona_registro, str):
            continue
        if zona_registro.strip().casefold() != zona_buscada:
            continue

        try:
            fecha_registro = date.fromisoformat(registro.get("fecha", ""))
        except (TypeError, ValueError):
            continue

        if fecha_inicio <= fecha_registro <= fecha_referencia:
            seleccionados.append(registro)

    seleccionados.sort(key=lambda registro: registro["fecha"])
    if not seleccionados:
        return None

    temperaturas = [registro["temperatura"] for registro in seleccionados]
    humedades = [registro["humedad"] for registro in seleccionados]
    vientos = [registro["viento"] for registro in seleccionados]
    lluvias = [registro["lluvia"] for registro in seleccionados]

    alertas_por_registro = [
        calcular_alertas(registro) for registro in seleccionados
    ]
    total_alertas = sum(len(alertas) for alertas in alertas_por_registro)
    registros_con_alertas = sum(bool(alertas) for alertas in alertas_por_registro)

    return {
        "zona": seleccionados[0]["zona"].strip(),
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_referencia,
        "numero_registros": len(seleccionados),
        "temperatura_media": mean(temperaturas),
        "temperatura_maxima": max(temperaturas),
        "temperatura_minima": min(temperaturas),
        "humedad_media": mean(humedades),
        "viento_medio": mean(vientos),
        "viento_maximo": max(vientos),
        "lluvia_acumulada": sum(lluvias),
        "lluvia_media": mean(lluvias),
        "dias_con_lluvia": sum(
            registro["lluvia"] > 0 for registro in seleccionados
        ),
        "total_alertas": total_alertas,
        "registros_con_alertas": registros_con_alertas,
        "registros": seleccionados,
    }
