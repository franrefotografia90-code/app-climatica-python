"""Pruebas del flujo entre la validación del registro y sus alertas."""

from app_climatica.alertas import calcular_alertas
from app_climatica.validaciones import validar_registro


def _registro(**cambios):
    registro = {
        "fecha": "2026-12-01",
        "zona": "Centro",
        "temperatura": 20.0,
        "humedad": 50.0,
        "viento": 15.0,
        "lluvia": 0.0,
    }
    registro.update(cambios)
    return registro


def test_registro_valido_sin_riesgo_no_genera_alertas():
    registro = _registro()

    valido, mensaje = validar_registro(registro)

    assert valido is True
    assert mensaje == "Registro válido"
    assert calcular_alertas(registro) == []


def test_registro_valido_con_tres_riesgos_activa_todas_las_alertas():
    registro = _registro(temperatura=41, viento=80, lluvia=20)

    valido, _ = validar_registro(registro)

    assert valido is True
    assert calcular_alertas(registro) == [
        "ALERTA DE CALOR: temperatura superior a 40 °C",
        "ALERTA DE VIENTO: velocidad igual o superior a 80 km/h",
        "ALERTA DE LLUVIA: precipitación igual o superior a 20 mm diarios",
    ]


def test_validar_y_calcular_alertas_no_modifica_el_registro():
    registro = _registro(temperatura=41, viento=80, lluvia=20)
    copia = registro.copy()

    valido, _ = validar_registro(registro)
    alertas = calcular_alertas(registro)

    assert valido is True
    assert len(alertas) == 3
    assert registro == copia


def test_registro_invalido_por_humedad_fuera_de_rango_es_rechazado():
    valido, mensaje = validar_registro(_registro(humedad=101))

    assert valido is False
    assert "humedad" in mensaje.lower()
    assert "entre 0 y 100" in mensaje
