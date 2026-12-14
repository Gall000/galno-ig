"""Sincroniza la revisión de publicaciones con una base de Notion."""
from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Callable
from urllib.parse import quote

import requests

from galno_ig.cola import Post, caption, cargar_cola, guardar_post
from galno_ig.semana import aprobar, posts_de_semana

API = "https://api.notion.com/v1"


def _texto(texto: str) -> list[dict]:
    return [{"type": "text", "text": {"content": texto[i:i + 2000]}}
            for i in range(0, len(texto), 2000)]


def _externo(url: str) -> dict:
    return {"type": "external", "external": {"url": url}}


def _parrafo(texto: str) -> dict:
    return {"type": "paragraph", "paragraph": {"rich_text": _texto(texto)}}


class Notion:
    def __init__(self, token: str, base_id: str):
        self.base_id = base_id
        self._s = requests.Session()
        self._s.headers.update({"Authorization": f"Bearer {token}", "Notion-Version": "2022-06-28"})

    def _pedir(self, metodo: str, ruta: str, datos: dict) -> dict:
        respuesta = self._s.request(metodo, f"{API}/{ruta}", json=datos, timeout=30)
        respuesta.raise_for_status()
        return respuesta.json()

    def crear(self, post: Post, base_url: str) -> str:
        padre = f"{base_url.rstrip('/')}/cola/{quote(post.id, safe='')}"
        imagenes = [_externo(f"{padre}/{quote(a)}") for a in post.archivos
                    if a.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif"))]
        bloques = [{"type": "image", "image": imagen} for imagen in imagenes]
        if post.tipo == "reel":
            guion = (post.carpeta / "guion.md").read_text(encoding="utf-8")
            bloques += [_parrafo(guion), _parrafo("Al aprobar el reel, la voz se genera con ElevenLabs "
                                                  "si el entorno puede renderizarlo.")]
        datos = {
            "parent": {"database_id": self.base_id},
            "properties": {
                "Nombre": {"title": _texto(post.id)},
                "Fecha": {"date": {"start": post.fecha_hora.isoformat()}},
                "Tipo": {"select": {"name": post.tipo}},
                "Estado": {"select": {"name": "Pendiente"}},
                "Texto": {"rich_text": _texto(caption(post)[:2000])},
            },
            "children": bloques,
        }
        if imagenes:
            datos["cover"] = imagenes[0]
        return self._pedir("POST", "pages", datos)["id"]

    def decisiones(self):
        consulta = {"filter": {"or": [
            {"property": "Estado", "select": {"equals": estado}}
            for estado in ("Aprobado", "Rechazado")
        ]}}
        while True:
            pagina = self._pedir("POST", f"databases/{self.base_id}/query", consulta)
            yield from pagina["results"]
            if not pagina["has_more"]:
                break
            consulta["start_cursor"] = pagina["next_cursor"]

    def marcar_error(self, pagina: dict, mensaje: str) -> None:
        textos = pagina["properties"].get("Error", {}).get("rich_text", [])
        actual = "".join(t.get("plain_text", t.get("text", {}).get("content", "")) for t in textos)
        mensaje = mensaje[:2000]
        if actual != mensaje:
            self._pedir("PATCH", f"pages/{pagina['id']}", {
                "properties": {"Error": {"rich_text": _texto(mensaje)}},
            })


def subir(notion: Notion, cola: Path, lunes: date, base_url: str) -> None:
    posts = cargar_cola(cola)
    semana = {p.id for p in posts_de_semana(posts, lunes)}
    for post in posts:
        if post.estado == "borrador" and not post.notion_id and (post.id in semana or post.reserva):
            post.notion_id = notion.crear(post, base_url)
            guardar_post(post)
            print(f"{post.id}: enviado a Notion")


def traer(notion: Notion, cola: Path, sonorizar: Callable[[Post], None]) -> None:
    errores: list[str] = []
    posts = {p.notion_id: p for p in cargar_cola(cola, errores) if p.notion_id}
    for error in errores:
        print(error)
    for pagina in notion.decisiones():
        post = posts.get(pagina["id"])
        if post is None:
            continue
        estado = pagina["properties"]["Estado"]["select"]["name"]
        if estado == "Rechazado" and post.estado in ("borrador", "aprobado"):
            post.estado = "rechazado"
            post.extra.pop("contenido_aprobado", None)
            guardar_post(post)
        elif post.estado != "borrador":
            if (post.estado, estado) in (("aprobado", "Aprobado"), ("rechazado", "Rechazado")):
                notion.marcar_error(pagina, "")
            continue
        elif estado == "Aprobado":
            try:
                aprobar(post)
            except ValueError as exc:
                notion.marcar_error(pagina, str(exc))
                continue
            if post.tipo == "reel" and post.necesita_audio:
                sonorizar(post)
        else:
            continue
        mensaje = "Falta voz" if post.estado == "borrador" and post.necesita_audio else ""
        notion.marcar_error(pagina, mensaje)
        print(f"{post.id}: {mensaje or post.estado}")
