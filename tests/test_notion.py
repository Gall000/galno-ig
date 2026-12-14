import json
from contextlib import nullcontext
from datetime import datetime

import pytest
import responses

from galno_ig import __main__ as cli, video
from galno_ig.cola import Post, cargar_post, guardar_post
from galno_ig.notion import API
from galno_ig.publicar import pendientes
from galno_ig.semana import aprobar

QUERY = f"{API}/databases/base/query"
BASE = "https://ejemplo.invalid/galno-ig"


@pytest.fixture
def cola(tmp_path, monkeypatch):
    carpeta = tmp_path / "cola"
    carpeta.mkdir()
    monkeypatch.setattr(cli, "RAIZ", tmp_path)
    monkeypatch.setattr(cli, "COLA", carpeta)
    for nombre in ("NOTION_TOKEN", "NOTION_PUBLICACIONES_DB", "BASE_URL",
                   "ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID"):
        monkeypatch.delenv(nombre, raising=False)
    return carpeta


@pytest.fixture
def conectado(cola):
    (cola.parent / ".env").write_text(
        f"NOTION_TOKEN=prueba\nNOTION_PUBLICACIONES_DB=base\nBASE_URL={BASE}/\n", encoding="utf-8",
    )
    return cola


def crear(cola, id, fecha="2026-11-17T12:00:00-03:00", **campos):
    carpeta = cola / id
    carpeta.mkdir()
    datos = dict(tipo="imagen", archivos=["01.jpg"], estado="borrador", texto="Hola", hashtags=["galno"])
    post = Post(id, carpeta, datetime.fromisoformat(fecha), **(datos | campos))
    for archivo in post.archivos:
        (carpeta / archivo).write_bytes(b"prueba")
    guardar_post(post)
    return post


def pagina(id, estado, error=""):
    return {"id": id, "properties": {
        "Estado": {"select": {"name": estado}},
        "Error": {"rich_text": [{"plain_text": error}] if error else []},
    }}


def consultar(*paginas, cursor=None):
    responses.post(QUERY, json={"results": paginas, "has_more": cursor is not None, "next_cursor": cursor})


def contenido(propiedad):
    return propiedad[0]["text"]["content"]


@responses.activate
def test_subir_payload_y_no_duplica(conectado, monkeypatch):
    monkeypatch.setenv("NOTION_TOKEN", "precedencia")
    carrusel = crear(conectado, "carrusel", tipo="carrusel", archivos=["01.jpg", "02.jpg"])
    reel = crear(conectado, "reel", tipo="reel", archivos=["reel.mp4"], necesita_audio=True)
    (reel.carpeta / "guion.md").write_text("[0-3 s] Hola.", encoding="utf-8")
    reserva = crear(conectado, "reserva", "2026-12-01T12:00:00-03:00", reserva=True, texto="x" * 2001)
    crear(conectado, "fuera", "2026-12-01T12:00:00-03:00")
    crear(conectado, "rechazado", estado="rechazado")
    crear(conectado, "vinculado", notion_id="anterior")
    crear(conectado, "aprobado", estado="aprobado")
    for post in (carrusel, reel, reserva):
        responses.post(f"{API}/pages", json={"id": f"notion-{post.id}"}, match=[
            responses.matchers.header_matcher(
                {"Authorization": "Bearer precedencia", "Notion-Version": "2022-06-28"},
            ),
        ])
    cli.main(["notion", "subir", "2026-11-16"])
    cli.main(["notion", "subir", "2026-11-16"])
    assert len(responses.calls) == 3
    carga, video, larga = [json.loads(llamada.request.body) for llamada in responses.calls]
    assert carga["parent"] == {"database_id": "base"}
    assert carga["properties"] == {
        "Nombre": {"title": [{"type": "text", "text": {"content": "carrusel"}}]},
        "Fecha": {"date": {"start": carrusel.fecha_hora.isoformat()}},
        "Tipo": {"select": {"name": "carrusel"}},
        "Estado": {"select": {"name": "Pendiente"}},
        "Texto": {"rich_text": [{"type": "text", "text": {"content": "Hola\n\n#galno"}}]},
    }
    assert [b["image"]["external"]["url"] for b in carga["children"]] == [
        f"{BASE}/cola/carrusel/{a}" for a in carrusel.archivos
    ]
    assert carga["cover"] == carga["children"][0]["image"]
    assert contenido(video["children"][0]["paragraph"]["rich_text"]) == "[0-3 s] Hola."
    assert "ElevenLabs" in contenido(video["children"][1]["paragraph"]["rich_text"])
    assert len(contenido(larga["properties"]["Texto"]["rich_text"])) == 2000
    for post in (carrusel, reel, reserva):
        assert cargar_post(post.carpeta).notion_id == f"notion-{post.id}"


@responses.activate
def test_traer_decisiones_validacion_paginacion_e_idempotencia(conectado):
    bueno = crear(conectado, "bueno", notion_id="si")
    malo = crear(conectado, "malo", notion_id="error", hashtags=[])
    rechazado = crear(conectado, "rechazado", notion_id="no", estado="aprobado", reserva=True)
    consultar(pagina("si", "Aprobado"), pagina("no", "Rechazado"), cursor="siguiente")
    consultar(pagina("error", "Aprobado"))
    responses.patch(f"{API}/pages/error", json={})
    cli.main(["notion", "traer"])
    assert json.loads(responses.calls[1].request.body)["start_cursor"] == "siguiente"
    error = contenido(json.loads(responses.calls[2].request.body)["properties"]["Error"]["rich_text"])
    assert "hashtags" in error
    posts = [cargar_post(p.carpeta) for p in (bueno, malo, rechazado)]
    assert [p.estado for p in posts] == ["aprobado", "borrador", "rechazado"]
    assert pendientes(posts, bueno.fecha_hora) == ([posts[0]], [])
    consultar(pagina("si", "Aprobado"), pagina("no", "Aprobado"), pagina("error", "Aprobado", error))
    cli.main(["notion", "traer"])
    assert len(responses.calls) == 4
    post = cargar_post(rechazado.carpeta)
    assert post.estado == "rechazado"
    with pytest.raises(ValueError, match="publicación rechazada"):
        aprobar(post)


@pytest.mark.parametrize("variable", ["NOTION_TOKEN", "NOTION_PUBLICACIONES_DB"])
@pytest.mark.parametrize("comando", [["traer"], ["subir", "2026-11-16"]])
@responses.activate
def test_sin_credenciales(cola, monkeypatch, comando, variable):
    for nombre in {"NOTION_TOKEN", "NOTION_PUBLICACIONES_DB"} - {variable}:
        monkeypatch.setenv(nombre, "prueba")
    with pytest.raises(SystemExit, match=variable):
        cli.main(["notion", *comando])
    assert not responses.calls


@pytest.mark.parametrize("resultado", ["con voz", "fallo de render", "sin credenciales"])
@responses.activate
def test_traer_reel(conectado, monkeypatch, resultado):
    render_disponible = resultado == "con voz"
    reel = crear(conectado, "reel", notion_id="reel", tipo="reel",
                 archivos=["reel.mp4"], necesita_audio=True)
    (reel.carpeta / "guion.md").write_text("[0-3 s] Hola.", encoding="utf-8")
    (reel.carpeta / "reel.yaml").write_text("plantilla: reel-demo\nduracion_s: 3\n", encoding="utf-8")
    if resultado != "sin credenciales":
        monkeypatch.setenv("ELEVENLABS_API_KEY", "prueba")
        monkeypatch.setenv("ELEVENLABS_VOICE_ID", "lucas")
    monkeypatch.setattr(video, "pagina", lambda *args: nullcontext())
    monkeypatch.setattr(cli, "_duracion_audio", lambda ruta: 3)

    def render(plantilla, datos, duracion, salida, audio):
        salida.write_bytes(b"reel con voz")
        if not render_disponible:
            raise RuntimeError("falló el navegador")

    monkeypatch.setattr(video, "render_reel", render)
    consultar(pagina("reel", "Aprobado"))
    if resultado != "sin credenciales":
        responses.post("https://api.elevenlabs.io/v1/text-to-speech/lucas", body=b"voz")
    if not render_disponible:
        responses.patch(f"{API}/pages/reel", json={}, match=[
            responses.matchers.json_params_matcher({
                "properties": {"Error": {"rich_text": [{"type": "text", "text": {"content": "Falta voz"}}]}},
            }),
        ])
    cli.main(["notion", "traer"])
    post = cargar_post(reel.carpeta)
    assert post.estado == ("aprobado" if render_disponible else "borrador")
    assert post.necesita_audio is not render_disponible
    assert bool(post.extra.get("contenido_aprobado")) is not render_disponible
    assert (reel.carpeta / "reel.mp4").read_bytes() == (b"reel con voz" if render_disponible else b"prueba")
