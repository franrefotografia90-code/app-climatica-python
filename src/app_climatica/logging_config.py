"""Configuración del sistema de logging de la aplicación."""

import logging
from pathlib import Path


RUTA_LOG = Path(__file__).resolve().parents[2] / "logs" / "app.log"


def configurar_logging():
    """Configura el logging de la aplicación."""

    RUTA_LOG.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
        handlers=[
            logging.FileHandler(
                RUTA_LOG,
                encoding="utf-8"
            ),
            logging.StreamHandler()
        ]
    )