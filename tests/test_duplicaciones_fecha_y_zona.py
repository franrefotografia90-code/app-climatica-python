"""Pruebas específicas para evitar duplicados por fecha y zona."""

from app_climatica.almacenamiento import existe_registro


def test_detecta_duplicado_por_fecha_y_zona():
    registros = [
        {"fecha": "2026-11-23", "zona": "Centro"},
        {"fecha": "2026-11-24", "zona": "Norte"},
    ]

    assert existe_registro(registros, "2026-11-23", "Centro") is True


def test_detecta_duplicado_ignorando_mayusculas_y_espacios():
    registros = [{"fecha": "2026-11-23", "zona": "Centro"}]

    assert existe_registro(registros, "2026-11-23", "  cENTRO  ") is True


def test_no_considera_duplicado_si_cambia_fecha_o_zona():
    registros = [{"fecha": "2026-11-23", "zona": "Centro"}]

    assert existe_registro(registros, "2026-11-24", "Centro") is False
    assert existe_registro(registros, "2026-11-23", "Norte") is False


def test_lista_vacia_no_contiene_duplicados():
    assert existe_registro([], "2026-11-23", "Centro") is False
