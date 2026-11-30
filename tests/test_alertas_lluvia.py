"""Pruebas unitarias de la alerta por lluvia intensa."""

from app_climatica.alertas import UMBRAL_LLUVIA_INTENSA_MM, calcular_alertas


def _registro(lluvia: int | float) -> dict:
    """Construye un registro válido de ejemplo con la lluvia indicada."""
    return {
        "fecha": "2026-11-30",
        "zona": "Centro",
        "temperatura": 20.0,
        "humedad": 50.0,
        "viento": 15.0,
        "lluvia": lluvia,
    }


def test_umbral_de_lluvia_intensa_es_20_mm():
    assert UMBRAL_LLUVIA_INTENSA_MM == 20


def test_lluvia_igual_al_umbral_activa_alerta():
    assert calcular_alertas(_registro(20)) == [
        "ALERTA DE LLUVIA: precipitación igual o superior a 20 mm diarios"
    ]


def test_lluvia_superior_al_umbral_activa_alerta():
    alertas = calcular_alertas(_registro(35.5))

    assert len(alertas) == 1
    assert "ALERTA DE LLUVIA" in alertas[0]


def test_lluvia_inferior_al_umbral_no_activa_alerta():
    assert calcular_alertas(_registro(19.9)) == []


def test_lluvia_cero_no_activa_alerta():
    assert calcular_alertas(_registro(0)) == []
