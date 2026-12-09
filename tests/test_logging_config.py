"""Pruebas de la configuración centralizada de logging."""

import logging

from app_climatica import logging_config


def test_configurar_logging_es_idempotente_y_escribe_en_archivo(
    monkeypatch, tmp_path
):
    """Dos llamadas consecutivas no duplican handlers ni entradas de log."""
    logger_raiz = logging.getLogger()
    nivel_original = logger_raiz.level

    for handler in list(logger_raiz.handlers):
        if getattr(handler, "_app_climatica_handler", False):
            logger_raiz.removeHandler(handler)
            handler.close()

    ruta_log = tmp_path / "logs" / "app.log"
    monkeypatch.setattr(logging_config, "RUTA_LOG", ruta_log)

    try:
        logging_config.configurar_logging()
        logging_config.configurar_logging()
        handlers_app = [
            handler for handler in logger_raiz.handlers
            if getattr(handler, "_app_climatica_handler", False)
        ]
        tipos = [getattr(handler, "_app_climatica_tipo", None) for handler in handlers_app]
        assert tipos.count("archivo") == 1
        assert tipos.count("consola") == 1

        logging.getLogger("app_climatica.prueba").info("evento de prueba")
        contenido = ruta_log.read_text(encoding="utf-8")
        assert contenido.count("evento de prueba") == 1
    finally:
        for handler in list(logger_raiz.handlers):
            if getattr(handler, "_app_climatica_handler", False):
                logger_raiz.removeHandler(handler)
                handler.close()
        logger_raiz.setLevel(nivel_original)
