"""Pruebas de consulta de emergencias activas y su periodo de fechas."""

import json
from datetime import date

from app_climatica import cli
from app_climatica.consultas import filtrar_por_periodo_emergencias


def _registro(fecha, zona="Centro", temperatura=20, viento=10, lluvia=0):
    return {
        "fecha": fecha,
        "zona": zona,
        "temperatura": temperatura,
        "humedad": 60,
        "viento": viento,
        "lluvia": lluvia,
    }


def test_filtrar_periodo_incluye_hoy_y_ayer_y_excluye_otras_fechas():
    registros = [
        _registro("2026-12-03"),
        _registro("2026-12-02"),
        _registro("2026-12-01"),
        _registro("2026-12-04"),
        _registro("fecha-invalida"),
    ]

    resultado = filtrar_por_periodo_emergencias(
        registros, date(2026, 12, 3)
    )

    assert resultado == registros[:2]


def test_consulta_informa_cuando_no_hay_registros_en_el_periodo(
    tmp_path, capsys
):
    ruta = tmp_path / "registros.json"
    ruta.write_text(json.dumps([_registro("2026-12-01")]), encoding="utf-8")

    resultado = cli.consultar_emergencias_activas(ruta, date(2026, 12, 3))

    assert resultado == []
    assert "No hay datos disponibles" in capsys.readouterr().out


def test_consulta_distingue_registros_sin_alertas(tmp_path, capsys):
    ruta = tmp_path / "registros.json"
    ruta.write_text(json.dumps([_registro("2026-12-03")]), encoding="utf-8")

    resultado = cli.consultar_emergencias_activas(ruta, date(2026, 12, 3))

    assert resultado == []
    assert "No se han detectado emergencias activas" in capsys.readouterr().out


def test_consulta_muestra_todas_las_alertas_sin_modificar_el_json(
    tmp_path, capsys
):
    ruta = tmp_path / "registros.json"
    registro = _registro(
        "2026-12-02", "Norte", temperatura=41, viento=80, lluvia=20
    )
    contenido = json.dumps([registro], ensure_ascii=False)
    ruta.write_text(contenido, encoding="utf-8")

    resultado = cli.consultar_emergencias_activas(ruta, date(2026, 12, 3))

    salida = capsys.readouterr().out
    assert len(resultado) == 1
    assert len(resultado[0][1]) == 3
    assert "2026-12-02" in salida
    assert "Norte" in salida
    assert "41 °C" in salida
    assert "80 km/h" in salida
    assert "20 mm" in salida
    assert "ALERTA DE CALOR" in salida
    assert "ALERTA DE VIENTO" in salida
    assert "ALERTA DE LLUVIA" in salida
    assert ruta.read_text(encoding="utf-8") == contenido


def test_opcion_tres_consulta_emergencias_y_regresa_al_menu(monkeypatch, capsys):
    llamadas = []
    monkeypatch.setattr(cli, "consultar_emergencias_activas", lambda: llamadas.append(True))

    assert cli.ejecutar_opcion("3") is True

    assert llamadas == [True]
