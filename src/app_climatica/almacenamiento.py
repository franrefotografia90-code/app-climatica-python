"""Carga y persistencia de registros climáticos en formato JSON.

Este módulo gestiona la lectura y escritura segura del archivo de datos,
garantizando la integridad del contenido existente y evitando sobrescrituras
silenciosas o pérdidas de información.
"""

import json
import os
import sys
from typing import List, Dict, Tuple, Any


class AlmacenamientoError(Exception):
    """Excepción personalizada para errores controlados en almacenamiento."""
    pass


def cargar_registros(ruta: str = "data/registros.json") -> List[Dict[str, Any]]:
    """Lee y carga los registros existentes desde un archivo JSON.

    Args:
        ruta: Ruta relativa o absoluta al archivo JSON de registros.

    Returns:
        List[Dict[str, Any]]: Lista de diccionarios con los registros climáticos.
        Si el archivo no existe, devuelve una lista vacía.

    Raises:
        AlmacenamientoError: Si el archivo no tiene permisos de lectura,
            si el JSON está corrupto, o si su estructura no es una lista de diccionarios.
    """
    if not os.path.exists(ruta):
        return []

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            # Un archivo existente pero vacío no equivale a uno inexistente:
            # es JSON inválido y debe notificarse para evitar pérdida silenciosa.
            datos = json.loads(contenido)
    except PermissionError as e:
        error_msg = f"Error de permisos al leer '{ruta}': {e}"
        print(f"[ERROR ALMACENAMIENTO] {error_msg}", file=sys.stderr)
        raise AlmacenamientoError(error_msg) from e
    except json.JSONDecodeError as e:
        error_msg = f"El archivo '{ruta}' contiene JSON corrupto o inválido (línea {e.lineno}, columna {e.colno}): {e.msg}"
        print(f"[ERROR ALMACENAMIENTO] {error_msg}", file=sys.stderr)
        raise AlmacenamientoError(error_msg) from e
    except Exception as e:
        error_msg = f"Error inesperado al leer '{ruta}': {e}"
        print(f"[ERROR ALMACENAMIENTO] {error_msg}", file=sys.stderr)
        raise AlmacenamientoError(error_msg) from e

    # Validación de estructura: debe ser una lista
    if not isinstance(datos, list):
        error_msg = f"Estructura inválida en '{ruta}': se esperaba una lista de registros, pero se encontró {type(datos).__name__}."
        print(f"[ERROR ALMACENAMIENTO] {error_msg}", file=sys.stderr)
        raise AlmacenamientoError(error_msg)

    # Validar que cada elemento sea un diccionario
    for idx, item in enumerate(datos):
        if not isinstance(item, dict):
            error_msg = f"Registro inválido en la posición {idx} de '{ruta}': se esperaba un diccionario, pero se encontró {type(item).__name__}."
            print(f"[ERROR ALMACENAMIENTO] {error_msg}", file=sys.stderr)
            raise AlmacenamientoError(error_msg)

    return datos


def existe_registro(registros: List[Dict[str, Any]], fecha: str, zona: str) -> bool:
    """Comprueba si ya existe un registro con la misma combinación de fecha y zona.

    La comparación de zonas ignora diferencias entre mayúsculas y minúsculas
    y espacios exteriores.

    Args:
        registros: Lista de registros existentes.
        fecha: Fecha en formato AAAA-MM-DD.
        zona: Nombre de la zona geográfica.

    Returns:
        bool: True si ya existe, False en caso contrario.
    """
    zona_limpia = zona.strip().lower()
    fecha_limpia = fecha.strip()

    for reg in registros:
        if not isinstance(reg, dict):
            continue
        reg_fecha = str(reg.get("fecha", "")).strip()
        reg_zona = str(reg.get("zona", "")).strip().lower()
        if reg_fecha == fecha_limpia and reg_zona == zona_limpia:
            return True

    return False


def guardar_registros(registros: List[Dict[str, Any]], ruta: str = "data/registros.json") -> Tuple[bool, str]:
    """Guarda la lista completa de registros en formato JSON legible.

    Aplica escritura atómica segura mediante archivo temporal para evitar
    corrupción o pérdida de datos en caso de fallo durante la escritura.

    Args:
        registros: Lista de diccionarios a guardar.
        ruta: Ruta de destino para el archivo JSON.

    Returns:
        Tuple[bool, str]: (True, "Mensaje de éxito") o (False, "Mensaje de error").
    """
    if not isinstance(registros, list):
        return False, "La estructura a guardar debe ser una lista de registros."

    directorio = os.path.dirname(ruta)
    if directorio and not os.path.exists(directorio):
        try:
            os.makedirs(directorio, exist_ok=True)
        except Exception as e:
            error_msg = f"No se pudo crear el directorio '{directorio}': {e}"
            print(f"[ERROR ALMACENAMIENTO] {error_msg}", file=sys.stderr)
            return False, error_msg

    ruta_tmp = f"{ruta}.tmp"
    try:
        with open(ruta_tmp, "w", encoding="utf-8") as archivo_tmp:
            json.dump(registros, archivo_tmp, ensure_ascii=False, indent=4)
        
        # Reemplazo atómico en el sistema de archivos
        os.replace(ruta_tmp, ruta)
        return True, "Registros guardados correctamente."
    except Exception as e:
        if os.path.exists(ruta_tmp):
            try:
                os.remove(ruta_tmp)
            except OSError:
                pass
        error_msg = f"Error al guardar registros en '{ruta}': {e}"
        print(f"[ERROR ALMACENAMIENTO] {error_msg}", file=sys.stderr)
        return False, error_msg
