"""Generación de alertas meteorológicas.

Las alertas se calculan sobre registros previamente validados.
Los umbrales son reglas internas del proyecto educativo y no sustituyen
protocolos oficiales de emergencia.

Umbral MVP de calor: temperatura superior a 40 °C.
Umbral MVP de viento fuerte: velocidad igual o superior a 80 km/h.
Umbral MVP de lluvia intensa: acumulación diaria igual o superior a 20 mm.
"""

UMBRAL_CALOR_C = 40
UMBRAL_VIENTO_FUERTE_KMH = 80
UMBRAL_LLUVIA_INTENSA_MM = 20


def calcular_alertas(registro: dict) -> list[str]:
    """Devuelve las alertas activadas para un registro climático.

    El contrato del proyecto establece que el registro debe estar validado
    antes de analizarlo. Se evalúan independientemente las alertas de calor,
    viento fuerte y lluvia intensa.

    Args:
        registro: Diccionario con la estructura común de seis campos.

    Returns:
        Lista de mensajes para todas las alertas activadas. Si ninguna
        medición alcanza su umbral, devuelve una lista vacía.
    """
    temperatura = registro["temperatura"]
    viento = registro["viento"]
    lluvia = registro["lluvia"]
    alertas = []

    if temperatura > UMBRAL_CALOR_C:
        alertas.append("ALERTA DE CALOR: temperatura superior a 40 °C")

    if viento >= UMBRAL_VIENTO_FUERTE_KMH:
        alertas.append("ALERTA DE VIENTO: velocidad igual o superior a 80 km/h")

    if lluvia >= UMBRAL_LLUVIA_INTENSA_MM:
        alertas.append(
            "ALERTA DE LLUVIA: precipitación igual o superior a 20 mm diarios"
        )

    return alertas
