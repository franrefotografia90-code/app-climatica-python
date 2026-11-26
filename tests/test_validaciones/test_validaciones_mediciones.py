import pytest

from app_climatica.validaciones import validar_registro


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


def test_rechaza_claves_adicionales():
    registro = registro_valido(sensor="estacion-01")

    valido, mensaje = validar_registro(registro)

    assert valido is False
    assert "sensor" in mensaje
    assert "no permitido" in mensaje


def test_acepta_exactamente_las_seis_claves_del_contrato():
    registro = registro_valido()

    valido, _ = validar_registro(registro)

    assert valido is True
    assert len(registro) == 6


def test_entero_extremadamente_grande_se_rechaza_por_rango_sin_excepcion():
    registro = registro_valido(temperatura=10**1000)

    valido, mensaje = validar_registro(registro)

    assert valido is False
    assert "temperatura" in mensaje.lower()


def test_no_modifica_el_registro_recibido():
    registro = registro_valido()
    copia = registro.copy()

    validar_registro(registro)

    assert registro == copia
