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
    respuestas = iter(["1", "2", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(respuestas))

    main.main()

    salida = capsys.readouterr().out
    assert "Registro seleccionado" in salida
    assert "Consulta por zona seleccionada" in salida
