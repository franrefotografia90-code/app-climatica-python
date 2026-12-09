"""Configuración centralizada e idempotente del logging de la aplicación."""

import logging
from pathlib import Path


RUTA_LOG = Path(__file__).resolve().parents[2] / "logs" / "app.log"
FORMATO_LOG = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"


def configurar_logging() -> None:
    """Configura un destino de archivo y otro de consola sin duplicarlos.

    Puede invocarse varias veces sin añadir handlers repetidos. Los handlers
    externos se conservan; solo se sustituye el handler de archivo propio si
    cambia la ruta de destino.
    """
    ruta_log = Path(RUTA_LOG).resolve()
    ruta_log.parent.mkdir(parents=True, exist_ok=True)

    logger_raiz = logging.getLogger()
    logger_raiz.setLevel(logging.INFO)

    tiene_archivo = False
    tiene_consola = False

    for handler in list(logger_raiz.handlers):
        if not getattr(handler, "_app_climatica_handler", False):
            continue

        tipo = getattr(handler, "_app_climatica_tipo", None)
        if tipo == "archivo":
            if Path(handler.baseFilename).resolve() == ruta_log:
                tiene_archivo = True
            else:
                logger_raiz.removeHandler(handler)
                handler.close()
        elif tipo == "consola":
            tiene_consola = True

    if not tiene_archivo:
        handler_archivo = logging.FileHandler(ruta_log, encoding="utf-8")
        handler_archivo.setFormatter(logging.Formatter(FORMATO_LOG))
        handler_archivo._app_climatica_handler = True
        handler_archivo._app_climatica_tipo = "archivo"
        logger_raiz.addHandler(handler_archivo)

    if not tiene_consola:
        handler_consola = logging.StreamHandler()
        handler_consola.setFormatter(logging.Formatter(FORMATO_LOG))
        handler_consola._app_climatica_handler = True
        handler_consola._app_climatica_tipo = "consola"
        logger_raiz.addHandler(handler_consola)
