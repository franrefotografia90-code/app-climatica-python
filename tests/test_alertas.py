"""Pruebas unitarias de las alertas meteorológicas."""

from app_climatica.alertas import (
    UMBRAL_VIENTO_FUERTE_KMH,
    calcular_alertas,
)


def _registro(viento: int | float) -> dict:
    """Construye un registro de ejemplo con todos los campos del contrato."""
    return {
        "fecha": "2026-11-30",
        "zona": "Centro",
        "temperatura": 20.0,
        "humedad": 50.0,
        "viento": viento,
        "lluvia": 0.0,
    }


def test_umbral_de_viento_fuerte_es_80_kmh():
    assert UMBRAL_VIENTO_FUERTE_KMH == 80


def test_viento_igual_al_umbral_activa_alerta():
    resultado = calcular_alertas(_registro(80))

    assert resultado == [
        "ALERTA DE VIENTO: velocidad igual o superior a 80 km/h"
    ]


def test_viento_superior_al_umbral_activa_alerta():
    resultado = calcular_alertas(_registro(95.5))

    assert len(resultado) == 1
    assert "ALERTA DE VIENTO" in resultado[0]


def test_viento_inferior_al_umbral_no_activa_alerta():
    assert calcular_alertas(_registro(79.9)) == []


def test_viento_cero_no_activa_alerta():
    assert calcular_alertas(_registro(0)) == []
