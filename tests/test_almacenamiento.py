"""Pruebas unitarias para el módulo almacenamiento.py.

Cubre:
- Lectura de archivo JSON existente sin perder contenido.
- Caso de archivo inexistente (devuelve lista vacía).
- Caso de contenido inválido o corrupto (lanza AlmacenamientoError, registra error en stderr).
- Estructura no válida (no es lista, elementos no son diccionarios).
- Función existe_registro (normalización de espacios y mayúsculas/minúsculas).
- Guardado seguro sin sobrescribir silenciosamente.
"""

import json
import pytest
from app_climatica.almacenamiento import (
    cargar_registros,
    guardar_registros,
    existe_registro,
    AlmacenamientoError,
)


def test_cargar_registros_archivo_inexistente(tmp_path):
    """Si el archivo no existe, debe devolver una lista vacía sin errores."""
    ruta_inexistente = tmp_path / "no_existe.json"
    resultado = cargar_registros(str(ruta_inexistente))
    assert resultado == []


def test_cargar_registros_existente_valido(tmp_path):
    """Debe leer los datos existentes conservando su estructura original."""
    datos = [
        {
            "fecha": "2026-11-23",
            "zona": "Centro",
            "temperatura": 28.5,
            "humedad": 65,
            "viento": 15.0,
            "lluvia": 0.0,
        },
        {
            "fecha": "2026-11-24",
            "zona": "Norte",
            "temperatura": 18.0,
            "humedad": 80,
            "viento": 25.0,
            "lluvia": 5.2,
        },
    ]
    archivo = tmp_path / "registros.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    resultado = cargar_registros(str(archivo))
    assert len(resultado) == 2
    assert resultado == datos
    assert resultado[0]["zona"] == "Centro"
    assert resultado[1]["temperatura"] == 18.0


def test_cargar_registros_json_corrupto(tmp_path, capsys):
    """Si el JSON está roto/corrupto, debe lanzar AlmacenamientoError y registrar el error."""
    archivo_corrupto = tmp_path / "corrupto.json"
    archivo_corrupto.write_text("{ este json no es valido [", encoding="utf-8")

    with pytest.raises(AlmacenamientoError) as exc_info:
        cargar_registros(str(archivo_corrupto))

    assert "JSON corrupto o inválido" in str(exc_info.value)
    
    # Verificar que el error se muestra y registra en stderr
    captured = capsys.readouterr()
    assert "[ERROR ALMACENAMIENTO]" in captured.err


def test_cargar_registros_estructura_invalida_no_lista(tmp_path, capsys):
    """Si el JSON contiene un diccionario o primitivo en lugar de una lista, debe fallar."""
    archivo = tmp_path / "invalido.json"
    archivo.write_text(json.dumps({"clave": "valor"}), encoding="utf-8")

    with pytest.raises(AlmacenamientoError) as exc_info:
        cargar_registros(str(archivo))

    assert "se esperaba una lista" in str(exc_info.value)
    captured = capsys.readouterr()
    assert "[ERROR ALMACENAMIENTO]" in captured.err


def test_cargar_registros_elemento_no_diccionario(tmp_path, capsys):
    """Si la lista contiene elementos que no son diccionarios, debe fallar."""
    archivo = tmp_path / "invalido_elementos.json"
    archivo.write_text(json.dumps(["esto no es un dict", 123]), encoding="utf-8")

    with pytest.raises(AlmacenamientoError) as exc_info:
        cargar_registros(str(archivo))

    assert "se esperaba un diccionario" in str(exc_info.value)
    captured = capsys.readouterr()
    assert "[ERROR ALMACENAMIENTO]" in captured.err


def test_existe_registro_coincidencia():
    """Comprueba detección de duplicados con normalización de mayúsculas y espacios."""
    registros = [
        {"fecha": "2026-11-25", "zona": "Centro"},
        {"fecha": "2026-11-25", "zona": "Sur"},
    ]
    # Mismo día y zona idéntica o con variaciones de espacios/mayúsculas
    assert existe_registro(registros, "2026-11-25", "Centro") is True
    assert existe_registro(registros, "2026-11-25", "  centro  ") is True
    assert existe_registro(registros, "2026-11-25", "CENTRO") is True

    # Diferente zona o fecha
    assert existe_registro(registros, "2026-11-25", "Norte") is False
    assert existe_registro(registros, "2026-11-26", "Centro") is False


def test_guardar_registros_exitoso(tmp_path):
    """Prueba que el guardado escribe el archivo y se puede volver a leer intacto."""
    archivo = tmp_path / "subcarpeta" / "registros.json"
    datos = [{"fecha": "2026-11-25", "zona": "Oeste", "temperatura": 20.0}]

    exito, msg = guardar_registros(datos, str(archivo))
    assert exito is True

    cargados = cargar_registros(str(archivo))
    assert cargados == datos



def test_cargar_registros_archivo_existente_vacio_se_considera_corrupto(
    tmp_path,
):
    """Un archivo existente vacío no debe confundirse con uno inexistente."""
    archivo = tmp_path / "vacio.json"
    archivo.write_text("", encoding="utf-8")

    with pytest.raises(AlmacenamientoError):
        cargar_registros(str(archivo))


def test_guardar_registros_fallo_al_reemplazar_conserva_original(
    monkeypatch, tmp_path
):
    """Si falla el reemplazo atómico, el JSON original permanece intacto."""
    import app_climatica.almacenamiento as almacenamiento

    archivo = tmp_path / "registros.json"
    original = [{"fecha": "2026-11-22", "zona": "Norte"}]
    archivo.write_text(json.dumps(original), encoding="utf-8")

    def reemplazo_fallido(origen, destino):
        raise OSError("fallo simulado al reemplazar")

    monkeypatch.setattr(almacenamiento.os, "replace", reemplazo_fallido)

    exito, mensaje = guardar_registros(
        [{"fecha": "2026-11-23", "zona": "Centro"}], str(archivo)
    )

    assert exito is False
    assert "fallo simulado" in mensaje
    assert json.loads(archivo.read_text(encoding="utf-8")) == original
    assert not (tmp_path / "registros.json.tmp").exists()


def test_guardar_registros_datos_no_serializables_conserva_original(tmp_path):
    """Un error de serialización no debe destruir el archivo previo."""
    archivo = tmp_path / "registros.json"
    original = [{"fecha": "2026-11-22", "zona": "Norte"}]
    archivo.write_text(json.dumps(original), encoding="utf-8")

    exito, mensaje = guardar_registros([{"dato": object()}], str(archivo))

    assert exito is False
    assert "Error al guardar" in mensaje
    assert json.loads(archivo.read_text(encoding="utf-8")) == original
    assert not (tmp_path / "registros.json.tmp").exists()
