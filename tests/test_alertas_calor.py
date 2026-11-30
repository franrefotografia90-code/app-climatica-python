"""Pruebas unitarias de la alerta por calor."""

from app_climatica.alertas import UMBRAL_CALOR_C, calcular_alertas


def _registro(temperatura: int | float) -> dict:
    return {
        "fecha": "2026-11-30",
        "zona": "Centro",
        "temperatura": temperatura,
        "humedad": 50.0,
        "viento": 15.0,
        "lluvia": 0.0,
    }


def test_umbral_de_calor_es_superior_a_40_grados():
    assert UMBRAL_CALOR_C == 40


def test_temperatura_superior_a_40_activa_alerta():
    assert calcular_alertas(_registro(40.1)) == [
        "ALERTA DE CALOR: temperatura superior a 40 °C"
    ]


def test_temperatura_igual_a_40_no_activa_alerta():
    assert calcular_alertas(_registro(40)) == []


def test_temperatura_inferior_a_40_no_activa_alerta():
    assert calcular_alertas(_registro(39.9)) == []
