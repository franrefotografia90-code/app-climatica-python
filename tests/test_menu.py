"""Pruebas del menú y de la integración con el almacenamiento JSON."""

import json
import pytest

from app_climatica import cli as main


def _respuestas_registro(fecha="2026-11-23", zona="Centro", temperatura="28.5"):
    return [fecha, zona, temperatura, "65", "15", "0"]


def test_menu_muestra_las_cinco_opciones(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "5")

    main.main()

    salida = capsys.readouterr().out
    assert "1. Registrar datos climáticos" in salida
    assert "2. Consultar registros por zona" in salida
    assert "3. Consultar emergencias activas" in salida
    assert "4. Informe estadístico y gráficos por zona" in salida
    assert "5. Salir" in salida


def test_opcion_no_valida_no_cierra_la_aplicacion(monkeypatch, capsys):
    respuestas = iter(["9", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    main.main()

    salida = capsys.readouterr().out
    assert "Opción no válida" in salida
    assert "Saliendo de la aplicación" in salida


def test_opciones_de_registro_y_consulta_muestran_su_flujo(
    monkeypatch, capsys, tmp_path
):
    monkeypatch.setattr(main, "RUTA_REGISTROS", tmp_path / "registros.json")
    respuestas = iter(
        ["1", *_respuestas_registro(), "2", "Centro", "5"]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    main.main()

    salida = capsys.readouterr().out
    datos = json.loads((tmp_path / "registros.json").read_text(encoding="utf-8"))
    assert "Registro válido" in salida
    assert "Registro guardado correctamente" in salida
    assert "Consulta por zona seleccionada" in salida
    assert len(datos) == 1
    assert datos[0]["zona"] == "Centro"
    assert "No se detectaron alertas meteorológicas" in salida


@pytest.mark.parametrize(
    ("temperatura", "viento", "lluvia", "mensaje_alerta"),
    [
        (40.1, 15, 0, "ALERTA DE CALOR"),
        (20, 80, 0, "ALERTA DE VIENTO"),
        (20, 15, 20, "ALERTA DE LLUVIA"),
    ],
)
def test_registro_muestra_alerta_de_riesgo_en_el_menu(
    monkeypatch, capsys, tmp_path, temperatura, viento, lluvia, mensaje_alerta
):
    monkeypatch.setattr(main, "RUTA_REGISTROS", tmp_path / "registros.json")
    respuestas = iter(
        [
            "1", "2026-11-30", "Centro", str(temperatura), "50",
            str(viento), str(lluvia), "5",
        ]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    main.main()

    salida = capsys.readouterr().out
    datos = json.loads((tmp_path / "registros.json").read_text(encoding="utf-8"))
    assert len(datos) == 1
    assert mensaje_alerta in salida
    assert "ALERTAS METEOROLÓGICAS" in salida


def test_solicitar_registro_reintenta_campos_vacios_y_mediciones_invalidas(
    monkeypatch, capsys
):
    respuestas = iter(
        [
            "   ", "2026-11-23",
            "", "Centro",
            "veintiocho", "28,5",
            "", "65",
            "15", "0",
        ]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    registro = main.solicitar_registro()

    assert registro == {
        "fecha": "2026-11-23",
        "zona": "Centro",
        "temperatura": 28.5,
        "humedad": 65.0,
        "viento": 15.0,
        "lluvia": 0.0,
    }
    assert set(registro) == {
        "fecha", "zona", "temperatura", "humedad", "viento", "lluvia"
    }
    assert isinstance(registro["fecha"], str)
    assert isinstance(registro["zona"], str)
    assert all(
        isinstance(registro[campo], float)
        for campo in ("temperatura", "humedad", "viento", "lluvia")
    )
    salida = capsys.readouterr().out
    assert "El campo fecha no puede estar vacío" in salida
    assert "El campo zona no puede estar vacío" in salida
    assert "El campo temperatura debe ser un número" in salida
    assert "El campo humedad no puede estar vacío" in salida


def test_registrar_datos_repite_el_registro_si_una_medicion_supera_el_rango(
    monkeypatch, capsys, tmp_path
):
    monkeypatch.setattr(main, "RUTA_REGISTROS", tmp_path / "registros.json")
    respuestas = iter(
        [
            # Primer intento: temperatura fuera del rango admitido.
            "2026-11-23", "Centro", "80", "65", "15", "0",
            # Segundo intento: registro corregido.
            "2026-11-23", "Centro", "48", "65", "15", "0",
        ]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    registro = main.registrar_datos()

    assert registro["temperatura"] == 48.0
    salida = capsys.readouterr().out
    assert "entre -20 y 50" in salida
    assert "Vuelve a introducir los seis campos" in salida
    assert "Registro válido" in salida
    assert "Registro guardado correctamente" in salida


def test_solicitar_registro_no_devuelve_mediciones_fuera_de_rango(
    monkeypatch, capsys
):
    respuestas = iter(
        [
            "2026-11-23", "Centro", "80", "65", "15", "0",
            "2026-11-23", "Centro", "48", "65", "15", "0",
        ]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    registro = main.solicitar_registro()

    assert registro["temperatura"] == 48.0
    assert "entre -20 y 50" in capsys.readouterr().out


def test_registrar_datos_conserva_registros_anteriores(
    monkeypatch, tmp_path
):
    ruta = tmp_path / "registros.json"
    anterior = {
        "fecha": "2026-11-22", "zona": "Norte", "temperatura": 17.0,
        "humedad": 70.0, "viento": 8.0, "lluvia": 1.0,
    }
    ruta.write_text(json.dumps([anterior]), encoding="utf-8")
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))
    respuestas = iter(_respuestas_registro(fecha="2026-11-23", zona="Centro"))

    resultado = main.registrar_datos(ruta)

    datos = json.loads(ruta.read_text(encoding="utf-8"))
    assert resultado["zona"] == "Centro"
    assert datos == [anterior, resultado]


def test_registrar_datos_rechaza_duplicado_sin_modificar_json(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    anterior = {
        "fecha": "2026-11-23", "zona": "Centro", "temperatura": 20.0,
        "humedad": 60.0, "viento": 10.0, "lluvia": 0.0,
    }
    contenido_original = json.dumps([anterior])
    ruta.write_text(contenido_original, encoding="utf-8")
    respuestas = iter(_respuestas_registro(zona="  cENTRO  "))
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    resultado = main.registrar_datos(ruta)

    assert resultado is None
    assert ruta.read_text(encoding="utf-8") == contenido_original
    assert "Registro duplicado" in capsys.readouterr().out


def test_registrar_datos_no_sobrescribe_json_corrupto(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    contenido_original = "{ JSON roto"
    ruta.write_text(contenido_original, encoding="utf-8")
    respuestas = iter(_respuestas_registro())
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    resultado = main.registrar_datos(ruta)

    assert resultado is None
    assert ruta.read_text(encoding="utf-8") == contenido_original
    assert "No se pudieron cargar los registros" in capsys.readouterr().out


def test_registrar_datos_informa_fallo_de_escritura_y_conserva_json(
    monkeypatch, capsys, tmp_path
):
    ruta = tmp_path / "registros.json"
    anterior = [{"fecha": "2026-11-22", "zona": "Norte"}]
    contenido_original = json.dumps(anterior)
    ruta.write_text(contenido_original, encoding="utf-8")
    respuestas = iter(_respuestas_registro())
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))
    monkeypatch.setattr(
        main, "guardar_registros",
        lambda registros, ruta: (False, "fallo simulado de escritura"),
    )

    resultado = main.registrar_datos(ruta)

    assert resultado is None
    assert ruta.read_text(encoding="utf-8") == contenido_original
    assert "fallo simulado de escritura" in capsys.readouterr().out
