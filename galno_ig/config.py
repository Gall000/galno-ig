"""Configuración desde el entorno o el .env local."""
import os
from pathlib import Path


def valores(env: Path, *nombres: str) -> tuple[str, ...]:
    locales = {}
    if env.is_file():
        for linea in env.read_text(encoding="utf-8-sig").splitlines():
            nombre, _, valor = linea.partition("=")
            locales[nombre.strip()] = valor.strip()
    return tuple(os.environ.get(nombre, locales.get(nombre, "")).strip() for nombre in nombres)
