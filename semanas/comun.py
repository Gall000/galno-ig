"""Construcción y render de las publicaciones de cada semana."""
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from galno_ig.cola import Post, cargar_post, guardar_post
from galno_ig.render import render_carrusel, render_imagen
from galno_ig.video import render_reel

AR = timezone(timedelta(hours=-3))
COLA = Path(__file__).resolve().parent.parent / "cola"
WEB = "galno.com.ar"
MAS_WEB = "\n\nMás ejemplos en galno.com.ar (link en la bio)."


def fh(fecha: str, hora: int, minuto: int = 0) -> datetime:
    return datetime.fromisoformat(fecha).replace(hour=hora, minute=minuto, tzinfo=AR)


def generar(carruseles: dict, placas: dict, reels: dict, video: bool = True) -> None:
    for tipo, piezas in (("carrusel", carruseles), ("imagen", placas), ("reel", reels)):
        for id, spec in piezas.items():
            carpeta = COLA / id
            post_yaml = carpeta / "post.yaml"
            anterior = cargar_post(carpeta) if post_yaml.exists() else None
            if anterior and (anterior.estado != "borrador" or (tipo == "reel" and not anterior.necesita_audio)):
                print(f"{id}: conserva la publicación existente")
                continue
            carpeta.mkdir(parents=True, exist_ok=True)
            ejemplo = spec.get("ejemplo", False)
            archivos = ["01.jpg"]
            if tipo == "carrusel":
                slides = [{**slide, "ejemplo": ejemplo} for slide in spec["slides"]]
                archivos = [f"{i:02d}.jpg" for i in range(1, len(slides) + 1)]
            elif tipo == "reel":
                archivos = ["reel.mp4"]
                ficha = spec["ficha"]
                (carpeta / "reel.yaml").write_text(
                    yaml.safe_dump(ficha, allow_unicode=True, sort_keys=False), encoding="utf-8"
                )
                (carpeta / "guion.md").write_text(spec["guion"], encoding="utf-8")

            post = Post(
                id=id, carpeta=carpeta, fecha_hora=spec["fecha_hora"], tipo=tipo,
                archivos=archivos, texto=spec["texto"], hashtags=spec["hashtags"],
                estado="borrador", ejemplo=ejemplo, necesita_audio=tipo == "reel",
                extra={"tiktok_texto": spec["tiktok_texto"]} if spec.get("tiktok_texto") else {},
            )
            guardar_post(post)
            if tipo == "carrusel":
                render_carrusel(slides, carpeta)
            elif tipo == "imagen":
                render_imagen("placa", {**spec["datos"], "ejemplo": ejemplo}, carpeta / archivos[0])
            elif video:  # video=False: el reel se renderiza después con la estética nueva
                render_reel(ficha["plantilla"], ficha["datos"], ficha["duracion_s"], carpeta / archivos[0])
            print(f"{id}: {tipo}")
