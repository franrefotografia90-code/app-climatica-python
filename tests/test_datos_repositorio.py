"""Comprueba la integridad del histórico sintético versionado en el repositorio."""

from pathlib import Path

from app_climatica.almacenamiento import cargar_registros
from app_climatica.validaciones import validar_registro


RUTA_DATOS = Path(__file__).resolve().parents[1] / "data" / "registros.json"


def test_historico_del_repositorio_es_json_valido_y_conserva_registros():
    """El histórico comprometido se puede leer y todos sus registros son válidos."""
    registros = cargar_registros(str(RUTA_DATOS))
    assert registros, "El histórico de demostración no debe estar vacío."

    claves = set()
    for indice, registro in enumerate(registros):
        valido, mensaje = validar_registro(registro)
        assert valido, f"Registro {indice} no válido: {mensaje}"
        clave = (registro["fecha"].strip(), registro["zona"].strip().lower())
        assert clave not in claves, (
            f"Duplicado fecha + zona en el registro {indice}: {clave}"
        )
        claves.add(clave)

    assert len(claves) == len(registros)
