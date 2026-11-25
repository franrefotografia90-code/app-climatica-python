import pytest

from validaciones import validar_fecha, validar_zona, validar_registro


def registro_valido(**cambios):
    registro = {
        "fecha": "2026-11-25",
        "zona": "Centro",
        "temperatura": 20.5,
        "humedad": 65,
        "viento": 15.0,
        "lluvia": 0.0,
    }
    registro.update(cambios)
    return registro


@pytest.mark.parametrize(
    ("campo", "valor"),
    [
        ("temperatura", -20),
        ("temperatura", 50),
        ("humedad", 0),
        ("humedad", 100),
        ("viento", 0),
        ("viento", 150),
        ("lluvia", 0),
        ("lluvia", 125.5),
    ],
)
def test_acepta_limites_incluidos_y_valores_permitidos(campo, valor):
    valido, mensaje = validar_registro(registro_valido(**{campo: valor}))

    assert valido is True
    assert mensaje == "Registro válido"


@pytest.mark.parametrize(
    ("campo", "valor", "fragmento_error"),
    [
        ("temperatura", -20.01, "entre -20 y 50"),
        ("temperatura", 50.01, "entre -20 y 50"),
        ("humedad", -0.01, "entre 0 y 100"),
        ("humedad", 100.01, "entre 0 y 100"),
        ("viento", -0.01, "entre 0 y 150"),
        ("viento", 150.01, "entre 0 y 150"),
        ("lluvia", -0.01, "mayor o igual a 0"),
    ],
)
def test_rechaza_valores_fuera_de_rango(campo, valor, fragmento_error):
    valido, mensaje = validar_registro(registro_valido(**{campo: valor}))

    assert valido is False
    assert fragmento_error in mensaje


@pytest.mark.parametrize(
    "campo",
    ["temperatura", "humedad", "viento", "lluvia"],
)
@pytest.mark.parametrize(
    "valor",
    ["texto", "", None, True, False, float("nan"), float("inf"), -float("inf")],
)
def test_rechaza_tipos_no_numericos_booleanos_y_no_finitos(campo, valor):
    valido, mensaje = validar_registro(registro_valido(**{campo: valor}))

    assert valido is False
    assert campo in mensaje.lower()


def test_devuelve_solo_el_primer_error_segun_el_orden_del_contrato():
    registro = registro_valido(temperatura=80, humedad=150, viento=-1, lluvia=-2)

    valido, mensaje = validar_registro(registro)

    assert valido is False
    assert "temperatura" in mensaje.lower()


def test_rechaza_registro_que_no_es_diccionario():
    assert validar_registro(None) == (
        False,
        "El registro debe ser un diccionario",
    )


def test_rechaza_campo_obligatorio_ausente():
    registro = registro_valido()
    del registro["humedad"]

    valido, mensaje = validar_registro(registro)

    assert valido is False
    assert "humedad" in mensaje


def test_no_modifica_el_registro_recibido():
    registro = registro_valido()
    copia = registro.copy()

    validar_registro(registro)

    assert registro == copia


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
