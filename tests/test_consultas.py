"""Pruebas unitarias e integración de las consultas por zona."""

import json

from app_climatica import cli
from app_climatica.consultas import filtrar_por_zona


def _registros_ejemplo():
    return [
        {
            "fecha": "2026-11-23",
            "zona": "Centro",
            "temperatura": 28.5,
            "humedad": 65.0,
            "viento": 15.0,
            "lluvia": 0.0,
        },
        {
            "fecha": "2026-11-24",
            "zona": "Norte",
            "temperatura": 17.0,
            "humedad": 70.0,
            "viento": 8.0,
            "lluvia": 1.0,
        },
        {
            "fecha": "2026-11-25",
            "zona": " centro ",
            "temperatura": 25.0,
            "humedad": 68.0,
            "viento": 12.0,
            "lluvia": 0.5,
        },
    ]


def test_filtrar_por_zona_devuelve_solo_coincidencias():
    registros = _registros_ejemplo()

    resultado = filtrar_por_zona(registros, "Centro")

    assert len(resultado) == 2
    assert [registro["fecha"] for registro in resultado] == [
        "2026-11-23",
        "2026-11-25",
    ]


def test_filtrar_por_zona_ignora_mayusculas_y_espacios():
    registros = _registros_ejemplo()

    resultado = filtrar_por_zona(registros, "  cENTRO  ")

    assert len(resultado) == 2


def test_filtrar_por_zona_no_modifica_los_registros_originales():
    registros = _registros_ejemplo()
    copia_original = [registro.copy() for registro in registros]

    resultado = filtrar_por_zona(registros, "Centro")

    assert resultado == [registros[0], registros[2]]
    assert registros == copia_original
    assert resultado is not registros


def test_filtrar_por_zona_devuelve_lista_vacia_si_no_hay_coincidencias():
    assert filtrar_por_zona(_registros_ejemplo(), "Sur") == []


def test_filtrar_por_zona_rechaza_entrada_vacia():
    assert filtrar_por_zona(_registros_ejemplo(), "   ") == []
    assert filtrar_por_zona(_registros_ejemplo(), None) == []


def test_consultar_por_zona_muestra_resultados_sin_modificar_json(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    contenido = json.dumps(_registros_ejemplo(), ensure_ascii=False, indent=2)
    ruta.write_text(contenido, encoding="utf-8")
    contenido_original = ruta.read_bytes()
    monkeypatch.setattr(cli, "RUTA_REGISTROS", ruta)
    monkeypatch.setattr("builtins.input", lambda _: "Centro")

    resultado = cli.consultar_por_zona()

    salida = capsys.readouterr().out
    assert len(resultado) == 2
    assert "Consulta por zona seleccionada: Centro" in salida
    assert "REGISTROS DE ZONA" in salida
    assert "2026-11-23" in salida
    assert "2026-11-25" in salida
    assert "Norte" not in salida
    assert ruta.read_bytes() == contenido_original


def test_consultar_por_zona_informa_si_no_hay_resultados(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    ruta.write_text("[]", encoding="utf-8")
    contenido_original = ruta.read_bytes()
    monkeypatch.setattr(cli, "RUTA_REGISTROS", ruta)
    monkeypatch.setattr("builtins.input", lambda _: "Sur")

    resultado = cli.consultar_por_zona()

    salida = capsys.readouterr().out
    assert resultado == []
    assert "No se encontraron registros para la zona 'Sur'" in salida
    assert ruta.read_bytes() == contenido_original


def test_consultar_por_zona_reintenta_si_la_zona_esta_vacia(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    ruta.write_text("[]", encoding="utf-8")
    monkeypatch.setattr(cli, "RUTA_REGISTROS", ruta)
    respuestas = iter(["   ", "Centro"])
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    resultado = cli.consultar_por_zona()

    salida = capsys.readouterr().out
    assert resultado == []
    assert "La zona no puede estar vacía" in salida


def test_consultar_por_zona_no_modifica_json_corrupto(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    contenido_original = "{ JSON roto"
    ruta.write_text(contenido_original, encoding="utf-8")
    monkeypatch.setattr(cli, "RUTA_REGISTROS", ruta)
    monkeypatch.setattr("builtins.input", lambda _: "Centro")

    resultado = cli.consultar_por_zona()

    salida = capsys.readouterr().out
    assert resultado is None
    assert "No se pudieron consultar los registros" in salida
    assert ruta.read_text(encoding="utf-8") == contenido_original
