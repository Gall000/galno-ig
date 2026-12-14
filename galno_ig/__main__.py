"""Comandos: python -m galno_ig {semana|aprobar|audio|voz|notion|exportar} ..."""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml

from galno_ig import notion
from galno_ig.cola import Post, cargar_cola, cargar_post, guardar_post
from galno_ig.config import valores
from galno_ig.semana import aprobar, exportar_business_suite, posts_de_semana, vista_html
from galno_ig.voz import credenciales, generar_voz

RAIZ = Path(__file__).resolve().parent.parent
COLA = RAIZ / "cola"
SALIDA = RAIZ / "salida"


def _duracion_audio(ruta: Path) -> float:
    import imageio_ffmpeg

    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-i", str(ruta)], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    if not m:
        raise ValueError(f"no pude leer la duración de {ruta}")
    h, mi, s = m.groups()
    return int(h) * 3600 + int(mi) * 60 + float(s)


def cmd_semana(a):
    lunes = date.fromisoformat(a.lunes)
    cola = cargar_cola(COLA)
    semana = posts_de_semana(cola, lunes)
    reservas = [p for p in cola if p.reserva and p not in semana and p.estado in ("borrador", "aprobado")]
    print(vista_html(semana + reservas, SALIDA / f"semana-{lunes}.html"))


def cmd_aprobar(a):
    ok = True
    for id in a.ids:
        p = cargar_post(COLA / id)
        try:
            aprobar(p)
            print(f"{id}: {'contenido aprobado, falta audio' if p.necesita_audio else 'aprobado'}")
        except ValueError as e:
            ok = False
            print(f"NO aprobado → {e}")
    sys.exit(0 if ok else 1)


def cmd_audio(a):
    """Copia el audio a la carpeta del reel, re-renderiza con voz y lo deja listo para salir."""
    p = cargar_post(COLA / a.id)
    if p.tipo != "reel":
        sys.exit(f"{a.id} no es un reel")
    origen = Path(a.archivo)
    voz = p.carpeta / f"voz{origen.suffix.lower()}"
    shutil.copy2(origen, voz)
    _aplicar_audio(p, voz)


def _aplicar_audio(p: Post, voz: Path, *, conservar_preview: bool = False):
    from galno_ig.video import render_reel

    spec = yaml.safe_load((p.carpeta / "reel.yaml").read_text(encoding="utf-8"))
    duracion = max(float(spec["duracion_s"]), _duracion_audio(voz) + 2.5)  # +2,5 s de cierre
    salida = p.carpeta / p.archivos[0]
    if conservar_preview:
        with TemporaryDirectory(dir=p.carpeta) as temporal:
            renderizado = Path(temporal) / salida.name
            render_reel(spec["plantilla"], spec.get("datos", {}), duracion, renderizado, audio=voz)
            renderizado.replace(salida)
    else:
        render_reel(spec["plantilla"], spec.get("datos", {}), duracion, salida, audio=voz)
    p.necesita_audio = False
    if p.extra.pop("contenido_aprobado", False):
        p.estado = "aprobado"
    guardar_post(p)
    print(f"{p.id}: reel con voz ({duracion:.1f} s), estado {p.estado}")


def cmd_voz(a):
    try:
        api_key, voice_id = credenciales(RAIZ / ".env")
    except ValueError as e:
        sys.exit(str(e))

    fallos = False
    for id in a.ids:
        try:
            p = cargar_post(COLA / id)
            if p.tipo != "reel":
                raise ValueError("no es un reel")
            voz = generar_voz(p.carpeta, api_key, voice_id, igual=a.igual)
            _aplicar_audio(p, voz)
        except (OSError, ValueError) as e:
            print(f"{id}: {e}", file=sys.stderr)
            fallos = True
    if fallos:
        sys.exit(1)


def cmd_exportar(a):
    lunes = date.fromisoformat(a.lunes)
    posts = [p for p in posts_de_semana(cargar_cola(COLA), lunes) if p.estado == "aprobado"]
    print(exportar_business_suite(posts, SALIDA / f"business-suite-{lunes}"))


def _voz_desde_notion(post: Post) -> None:
    try:
        api_key, voice_id = credenciales(RAIZ / ".env")
        # Comprobar las dependencias de render antes de pedir audio a ElevenLabs.
        from galno_ig.video import pagina

        with pagina(1, 1):
            pass
        voz = generar_voz(post.carpeta, api_key, voice_id, igual=False)
        _aplicar_audio(post, voz, conservar_preview=True)
    except Exception as exc:
        # Incluye los errores del navegador, ffmpeg y dependencias opcionales.
        print(f"{post.id}: falta audio ({exc})", file=sys.stderr)


def cmd_notion(a):
    nombres = ("NOTION_TOKEN", "NOTION_PUBLICACIONES_DB")
    token, base_id = valores(RAIZ / ".env", *nombres)
    faltan = [nombre for nombre, valor in zip(nombres, (token, base_id)) if not valor]
    if faltan:
        sys.exit(f"Faltan credenciales de Notion: {', '.join(faltan)}")
    cliente = notion.Notion(token, base_id)
    if a.accion == "subir":
        base_url, = valores(RAIZ / ".env", "BASE_URL")
        if not base_url:
            sys.exit("falta BASE_URL")
        notion.subir(cliente, COLA, a.lunes, base_url)
    else:
        notion.traer(cliente, COLA, _voz_desde_notion)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="galno_ig")
    sub = ap.add_subparsers(required=True)
    s = sub.add_parser("semana", help="genera la vista de la semana para aprobar")
    s.add_argument("lunes")
    s.set_defaults(f=cmd_semana)
    s = sub.add_parser("aprobar", help="aprueba publicaciones por id")
    s.add_argument("ids", nargs="+")
    s.set_defaults(f=cmd_aprobar)
    s = sub.add_parser("audio", help="carga la voz de un reel y lo re-renderiza")
    s.add_argument("id")
    s.add_argument("archivo")
    s.set_defaults(f=cmd_audio)
    s = sub.add_parser("voz", help="genera la voz de los reels con ElevenLabs y los re-renderiza")
    s.add_argument("ids", nargs="+")
    s.add_argument("--igual", action="store_true", help="permite guiones con notas ANTES DE APROBAR")
    s.set_defaults(f=cmd_voz)
    s = sub.add_parser("notion", help="sincroniza la aprobación desde Notion")
    acciones = s.add_subparsers(dest="accion", required=True)
    acciones.add_parser("subir", help="envía la semana y las reservas pendientes").add_argument(
        "lunes", type=date.fromisoformat,
    )
    acciones.add_parser("traer", help="aplica las decisiones de Notion")
    s.set_defaults(f=cmd_notion)
    s = sub.add_parser("exportar", help="exporta lo aprobado de la semana para Business Suite")
    s.add_argument("lunes")
    s.set_defaults(f=cmd_exportar)
    a = ap.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
