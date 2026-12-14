"""Generación de audio para reels con ElevenLabs."""
from __future__ import annotations

import os
import re
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote

import requests


def credenciales(env: Path) -> tuple[str, str]:
    locales = {}
    if env.is_file():
        for linea in env.read_text(encoding="utf-8-sig").splitlines():
            nombre, _, valor = linea.partition("=")
            locales[nombre.strip()] = valor.strip()
    nombres = ("ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID")
    api_key, voice_id = (os.environ.get(nombre, locales.get(nombre, "")).strip() for nombre in nombres)
    faltan = [nombre for nombre, valor in zip(nombres, (api_key, voice_id)) if not valor]
    if faltan:
        raise ValueError(f"Faltan credenciales de ElevenLabs: {', '.join(faltan)}")
    return api_key, voice_id


def texto_guion(guion: str, *, igual: bool = False) -> str:
    lineas = guion.splitlines()
    if not igual and any(linea.lstrip().startswith("ANTES DE APROBAR") for linea in lineas):
        raise ValueError("el guion tiene una nota «ANTES DE APROBAR». Usá --igual para generar la voz de todos modos")
    texto = " ".join(
        marca[1].strip()
        for linea in lineas
        if (marca := re.match(r"^\[\d+(?:\.\d+)?-\d+(?:\.\d+)? s\] (.*)$", linea)) and marca[1].strip()
    )
    if not texto:
        raise ValueError("el guion no tiene texto con marcas de tiempo")
    return texto


def generar_voz(carpeta: Path, api_key: str, voice_id: str, *, igual: bool) -> Path:
    texto = texto_guion((carpeta / "guion.md").read_text(encoding="utf-8"), igual=igual)
    try:
        respuesta = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{quote(voice_id, safe='')}",
            params={"output_format": "mp3_44100_128"},
            headers={"xi-api-key": api_key},
            json={"text": texto, "model_id": "eleven_multilingual_v2"},
            timeout=60,
            allow_redirects=False,
        )
    except requests.RequestException:
        raise ValueError("falló la conexión con ElevenLabs") from None
    if respuesta.status_code != 200:
        cuerpo = respuesta.text.replace(api_key, "[oculta]")[:300]
        raise ValueError(f"ElevenLabs respondió HTTP {respuesta.status_code}: {cuerpo}")

    voz = carpeta / "voz.mp3"
    archivo = NamedTemporaryFile(dir=carpeta, delete=False)
    temporal = Path(archivo.name)
    try:
        with archivo:
            archivo.write(respuesta.content)
        temporal.replace(voz)
    finally:
        temporal.unlink(missing_ok=True)
    return voz
