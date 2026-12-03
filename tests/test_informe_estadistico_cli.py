"""Pruebas de integración del informe estadístico desde la CLI."""

import json
from datetime import date

from app_climatica import cli


def _registro(fecha, zona="Centro", temperatura=20, humedad=50, viento=10, lluvia=0):
    return {
        "fecha": fecha,
        "zona": zona,
        "temperatura": temperatura,
        "humedad": humedad,
        "viento": viento,
        "lluvia": lluvia,
    }


def test_consultar_informe_muestra_graficos_y_resumen_sin_modificar_json(
    monkeypatch, tmp_path
):
    ruta = tmp_path / "registros.json"
    registros = [
        _registro("2026-12-01", temperatura=20, lluvia=0),
        _registro("2026-12-02", temperatura=25, lluvia=3),
    ]
    ruta.write_text(json.dumps(registros), encoding="utf-8")
    contenido_original = ruta.read_bytes()
    mostrados = []
    monkeypatch.setattr(cli.visual, "solicitar_texto", lambda _: " centro ")
    monkeypatch.setattr(
        cli.visual, "mostrar_graficos",
        lambda graficos, zona: mostrados.append(("graficos", zona, graficos)),
    )
    monkeypatch.setattr(
        cli.visual, "mostrar_resumen_estadistico",
        lambda resumen: mostrados.append(("resumen", resumen["zona"])),
    )

    resumen = cli.consultar_informe_estadistico(
        ruta, date(2026, 12, 2)
    )

    assert resumen["numero_registros"] == 2
    assert [elemento[0] for elemento in mostrados] == ["graficos", "resumen"]
    assert mostrados[0][1] == "Centro"
    assert ruta.read_bytes() == contenido_original


def test_consultar_informe_informa_si_no_hay_datos(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    ruta.write_text("[]", encoding="utf-8")
    monkeypatch.setattr(cli.visual, "solicitar_texto", lambda _: "Centro")

    resultado = cli.consultar_informe_estadistico(
        ruta, date(2026, 12, 2)
    )

    assert resultado is None
    assert "No hay registros para la zona 'Centro'" in capsys.readouterr().out


def test_consultar_informe_rechaza_zona_vacia(monkeypatch, capsys):
    monkeypatch.setattr(cli.visual, "solicitar_texto", lambda _: "   ")

    resultado = cli.consultar_informe_estadistico(
        fecha_referencia=date(2026, 12, 2)
    )

    assert resultado is None
    assert "La zona no puede estar vacía" in capsys.readouterr().out


def test_opcion_cuatro_invoca_informe_y_opcion_cinco_sale(monkeypatch, capsys):
    llamadas = []
    monkeypatch.setattr(
        cli, "consultar_informe_estadistico",
        lambda: llamadas.append("informe"),
    )

    assert cli.ejecutar_opcion("4") is True
    assert llamadas == ["informe"]
    assert cli.ejecutar_opcion("5") is False
    assert "Saliendo de la aplicación" in capsys.readouterr().out


def test_opcion_no_valida_indica_rango_actualizado(capsys):
    assert cli.ejecutar_opcion("9") is True
    assert "Selecciona 1, 2, 3, 4 o 5" in capsys.readouterr().out
