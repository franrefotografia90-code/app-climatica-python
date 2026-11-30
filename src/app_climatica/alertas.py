"""Generación de alertas meteorológicas.

Las alertas se calculan sobre registros previamente validados.
Los umbrales son reglas internas del proyecto educativo y no sustituyen
protocolos oficiales de emergencia.

Umbral MVP de viento fuerte: velocidad igual o superior a 80 km/h.
"""

UMBRAL_VIENTO_FUERTE_KMH = 80


def calcular_alertas(registro: dict) -> list[str]:
    """Devuelve las alertas activadas para un registro climático.

    El contrato del proyecto establece que el registro debe estar validado
    antes de analizarlo. Esta primera implementación cubre únicamente
    la alerta de viento de la tarea S2-04.

    Args:
        registro: Diccionario con la estructura común de seis campos.

    Returns:
        Lista de mensajes de alerta. Si el viento no alcanza el umbral,
        devuelve una lista vacía.
    """
    viento = registro["viento"]

    if viento >= UMBRAL_VIENTO_FUERTE_KMH:
        return [
            "ALERTA DE VIENTO: velocidad igual o superior a 80 km/h"
        ]

    return []
