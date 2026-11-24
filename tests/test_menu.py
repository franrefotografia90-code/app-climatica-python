"""Pruebas del menú principal de la aplicación climática."""

import main


def test_menu_muestra_las_tres_opciones(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "3")

    main.main()

    salida = capsys.readouterr().out
    assert "1. Registrar datos climáticos" in salida
    assert "2. Consultar registros por zona" in salida
    assert "3. Salir" in salida


def test_opcion_no_valida_no_cierra_la_aplicacion(monkeypatch, capsys):
    respuestas = iter(["9", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    main.main()

    salida = capsys.readouterr().out
    assert "Opción no válida" in salida
    assert "Saliendo de la aplicación" in salida


def test_opciones_de_registro_y_consulta_muestran_su_flujo(monkeypatch, capsys):
    respuestas = iter(
        ["1", "2026-11-23", "Centro", "28.5", "65", "15", "0", "2", "3"]
    )
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    main.main()

    salida = capsys.readouterr().out
    assert "Registro seleccionado" in salida
    assert "listos para validación" in salida
    assert "Todavía no se han guardado" in salida
    assert "Consulta por zona seleccionada" in salida


def test_solicitar_registro_reintenta_campos_vacios_y_mediciones_invalidas(
    monkeypatch, capsys
):
    respuestas = iter(
        [
            "   ",
            "2026-11-23",
            "",
            "Centro",
            "veintiocho",
            "28,5",
            "",
            "65",
            "15",
            "0",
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
    salida = capsys.readouterr().out
    assert "El campo fecha no puede estar vacío" in salida
    assert "El campo zona no puede estar vacío" in salida
    assert "El campo temperatura debe ser un número" in salida
    assert "El campo humedad no puede estar vacío" in salida
