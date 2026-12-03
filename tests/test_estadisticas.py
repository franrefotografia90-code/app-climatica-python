"""Pruebas del cálculo del informe estadístico por zona."""

from copy import deepcopy
from datetime import date

import pytest

from app_climatica.estadisticas import calcular_resumen_por_zona


def registro(fecha, zona="Centro", temperatura=20, humedad=50, viento=10, lluvia=0):
    return {
        "fecha": fecha,
        "zona": zona,
        "temperatura": temperatura,
        "humedad": humedad,
        "viento": viento,
        "lluvia": lluvia,
    }


def test_calcula_todos_los_indicadores_y_reutiliza_alertas():
    registros = [
        registro("2026-12-01", temperatura=20, humedad=60, viento=30, lluvia=0),
        registro("2026-12-02", temperatura=30, humedad=70, viento=80, lluvia=20),
        registro("2026-12-03", temperatura=25, humedad=65, viento=40, lluvia=5),
    ]

    resumen = calcular_resumen_por_zona(
        registros, "Centro", date(2026, 12, 3)
    )

    assert resumen["numero_registros"] == 3
    assert resumen["temperatura_media"] == 25
    assert resumen["temperatura_maxima"] == 30
    assert resumen["temperatura_minima"] == 20
    assert resumen["humedad_media"] == 65
    assert resumen["viento_medio"] == 50
    assert resumen["viento_maximo"] == 80
    assert resumen["lluvia_acumulada"] == 25
    assert resumen["lluvia_media"] == pytest.approx(25 / 3)
    assert resumen["dias_con_lluvia"] == 2
    assert resumen["total_alertas"] == 2
    assert resumen["registros_con_alertas"] == 1


def test_incluye_los_dos_limites_de_los_treinta_dias_y_hoy():
    registros = [
        registro("2026-11-05", temperatura=10),
        registro("2026-11-04", temperatura=99),
        registro("2026-12-04", temperatura=99),
        registro("2026-12-05", temperatura=99),
    ]

    resumen = calcular_resumen_por_zona(
        registros, "Centro", date(2026, 12, 4)
    )

    assert resumen["numero_registros"] == 2
    assert resumen["fecha_inicio"] == date(2026, 11, 5)
    assert resumen["fecha_fin"] == date(2026, 12, 4)
    assert resumen["temperatura_minima"] == 10


def test_filtra_solo_la_zona_seleccionada_y_normaliza_su_nombre():
    registros = [
        registro("2026-12-01", zona="Centro"),
        registro("2026-12-02", zona=" Norte "),
        registro("2026-12-03", zona="CENTRO"),
    ]

    resumen = calcular_resumen_por_zona(
        registros, " centro ", date(2026, 12, 3)
    )

    assert resumen["numero_registros"] == 2
    assert resumen["zona"] == "Centro"


def test_devuelve_none_si_no_hay_registros_en_el_periodo():
    registros = [registro("2026-10-01")]

    assert calcular_resumen_por_zona(
        registros, "Centro", date(2026, 12, 1)
    ) is None


def test_devuelve_none_para_zona_vacia_o_inexistente():
    registros = [registro("2026-12-01")]

    assert calcular_resumen_por_zona(
        registros, "   ", date(2026, 12, 1)
    ) is None
    assert calcular_resumen_por_zona(
        registros, "Norte", date(2026, 12, 1)
    ) is None


def test_precipitacion_media_incluye_registros_con_cero():
    registros = [
        registro("2026-12-01", lluvia=0),
        registro("2026-12-02", lluvia=10),
    ]

    resumen = calcular_resumen_por_zona(
        registros, "Centro", date(2026, 12, 2)
    )

    assert resumen["lluvia_acumulada"] == 10
    assert resumen["lluvia_media"] == 5
    assert resumen["dias_con_lluvia"] == 1


def test_registro_con_varias_alertas_suma_alertas_pero_cuenta_un_registro():
    registros = [
        registro(
            "2026-12-01", temperatura=41, viento=80, lluvia=20
        )
    ]

    resumen = calcular_resumen_por_zona(
        registros, "Centro", date(2026, 12, 1)
    )

    assert resumen["total_alertas"] == 3
    assert resumen["registros_con_alertas"] == 1


def test_no_modifica_los_registros_originales():
    registros = [
        registro("2026-12-01"),
        registro("2026-12-02", lluvia=3),
    ]
    originales = deepcopy(registros)

    calcular_resumen_por_zona(
        registros, "Centro", date(2026, 12, 2)
    )

    assert registros == originales


def test_ignora_fechas_invalidas_y_registros_de_otra_zona():
    registros = [
        registro("fecha-invalida"),
        registro("2026-12-01", zona="Norte"),
        registro("2026-12-02", zona="Centro"),
    ]

    resumen = calcular_resumen_por_zona(
        registros, "Centro", date(2026, 12, 2)
    )

    assert resumen["numero_registros"] == 1


def test_fecha_referencia_debe_ser_date():
    with pytest.raises(TypeError, match="datetime.date"):
        calcular_resumen_por_zona([], "Centro", "2026-12-01")
