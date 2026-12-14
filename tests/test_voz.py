from unittest.mock import Mock

import pytest
import responses

from galno_ig import __main__ as cli
from galno_ig import video
from galno_ig.cola import cargar_post
from galno_ig.voz import texto_guion


URL = "https://api.elevenlabs.io/v1/text-to-speech/lucas?output_format=mp3_44100_128"
GUION = "# Guion\n\n[0-3 s] ¿Hola?\nNota interna.\n[3-6.5 s] Chau.\n"


@pytest.fixture
def reel(tmp_path, monkeypatch):
    carpeta = tmp_path / "cola" / "demo"
    carpeta.mkdir(parents=True)
    (carpeta / "post.yaml").write_text(
        "fecha_hora: 2026-11-17T12:00:00-03:00\ntipo: reel\narchivos: [reel.mp4]\n"
        "necesita_audio: true\ncontenido_aprobado: true\n",
        encoding="utf-8",
    )
    (carpeta / "reel.yaml").write_text("plantilla: reel-demo\nduracion_s: 6\n", encoding="utf-8")
    (carpeta / "guion.md").write_text(GUION, encoding="utf-8")
    monkeypatch.setattr(cli, "RAIZ", tmp_path)
    monkeypatch.setattr(cli, "COLA", carpeta.parent)
    monkeypatch.setenv("ELEVENLABS_API_KEY", "clave-de-prueba")
    monkeypatch.setenv("ELEVENLABS_VOICE_ID", "lucas")
    monkeypatch.setattr(cli, "_duracion_audio", lambda ruta: 5)
    render = Mock()
    monkeypatch.setattr(video, "render_reel", render)
    return carpeta, render


def registrar_audio():
    responses.post(
        URL,
        body=b"mp3 de prueba",
        match=[
            responses.matchers.header_matcher({"xi-api-key": "clave-de-prueba"}),
            responses.matchers.json_params_matcher(
                {"text": "¿Hola? Chau.", "model_id": "eleven_multilingual_v2"}
            ),
        ],
    )


def test_texto_guion():
    assert texto_guion(GUION + "[6.5-7 s] \n") == "¿Hola? Chau."


@responses.activate
def test_voz_genera_audio_y_actualiza_reel(reel):
    carpeta, render = reel
    registrar_audio()
    cli.main(["voz", "demo"])
    voz = carpeta / "voz.mp3"
    assert voz.read_bytes() == b"mp3 de prueba"
    render.assert_called_once_with("reel-demo", {}, 7.5, carpeta / "reel.mp4", audio=voz)
    post = cargar_post(carpeta)
    assert post.necesita_audio is False
    assert post.estado == "aprobado"
    assert "contenido_aprobado" not in post.extra


@pytest.mark.parametrize("variable", ["ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID"])
@responses.activate
def test_voz_sin_credenciales(reel, monkeypatch, variable):
    monkeypatch.delenv(variable)
    with pytest.raises(SystemExit, match=variable):
        cli.main(["voz", "demo"])
    assert len(responses.calls) == 0
    reel[1].assert_not_called()


@responses.activate
def test_voz_lee_env_local(reel, monkeypatch):
    monkeypatch.delenv("ELEVENLABS_API_KEY")
    (cli.RAIZ / ".env").write_text("ELEVENLABS_API_KEY=clave-de-prueba\n", encoding="utf-8")
    registrar_audio()
    cli.main(["voz", "demo"])
    reel[1].assert_called_once()


@responses.activate
def test_voz_error_http(reel, capsys):
    carpeta, render = reel
    archivos = set(carpeta.iterdir())
    responses.post(URL, status=429, body="Límite: clave-de-prueba " + "x" * 400 + " FIN")
    with pytest.raises(SystemExit) as error:
        cli.main(["voz", "demo"])
    assert error.value.code == 1
    mensaje = capsys.readouterr().err
    assert "HTTP 429: Límite: [oculta]" in mensaje
    assert "clave-de-prueba" not in mensaje
    assert "FIN" not in mensaje
    assert set(carpeta.iterdir()) == archivos
    assert cargar_post(carpeta).necesita_audio is True
    render.assert_not_called()


@responses.activate
def test_voz_guion_pendiente(reel, capsys):
    carpeta, render = reel
    (carpeta / "guion.md").write_text(GUION + "ANTES DE APROBAR: revisar.\n", encoding="utf-8")
    with pytest.raises(SystemExit) as error:
        cli.main(["voz", "demo"])
    assert error.value.code == 1
    assert "ANTES DE APROBAR" in capsys.readouterr().err
    assert len(responses.calls) == 0
    render.assert_not_called()

    registrar_audio()
    cli.main(["voz", "demo", "--igual"])
    render.assert_called_once()
