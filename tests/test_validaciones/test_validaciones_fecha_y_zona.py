import pytest

from app_climatica.validaciones import validar_fecha, validar_zona


@pytest.mark.parametrize(
    "fecha",
    ["2026-1-2", "26-11-25", "2026/11/25", "2026-02-30", None, 20261125],
)
def test_validar_fecha_rechaza_formatos_o_tipos_invalidos(fecha):
    assert validar_fecha(fecha)[0] is False


@pytest.mark.parametrize("zona", ["", "   ", None, 123])
def test_validar_zona_rechaza_valores_invalidos(zona):
    assert validar_zona(zona)[0] is False


def test_validar_fecha_y_zona_aceptan_valores_validos():
    assert validar_fecha("2026-11-25")[0] is True
    assert validar_zona(" Centro ")[0] is True
