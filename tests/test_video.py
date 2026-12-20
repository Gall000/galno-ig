import wave

import imageio_ffmpeg

from galno_ig.video import render_reel
from galno_ig.render import html_de, pagina


def test_reel_corto_con_subtitulos_sin_marcas_por_palabra(tmp_path):
    datos = {
        "titulo": "¿Quién contesta a las once?",
        "duracion_ms": 4000,
        "subtitulos": [{"desde_ms": 0, "hasta_ms": 1800,
                        "texto": "Dejá un mensaje automático cuando estés de vacaciones."}],
    }
    archivo = tmp_path / "reel.html"
    archivo.write_text(html_de("reel-lista", datos), encoding="utf-8")
    with pagina(1080, 1920) as page:
        page.goto(archivo.as_uri())
        page.evaluate("document.fonts.ready.then(() => true)")
        for ms, texto in [(600, "Dejá un mensaje automático"), (1200, "cuando estés de vacaciones.")]:
            page.evaluate("t => __setTime(t)", ms)
            assert page.locator("#web-final").is_hidden()
            caja = page.locator(".caption:visible")
            assert caja.text_content() == texto
            assert caja.evaluate("""el => {
                const r = el.getBoundingClientRect();
                return r.bottom <= 1670 && r.right <= 910 &&
                    r.height <= 28 + Math.ceil(2 * parseFloat(getComputedStyle(el).lineHeight));
            }""")
        page.evaluate("__setTime(3900)")
        assert page.locator("#firma .wordmark circle").is_visible()
        assert page.locator("#firma circle").evaluate("el => el.style.opacity") == "1"

DATOS = {
    "titulo": "¿Seguís tomando pedidos por audio?",
    "negocio": "Pizzería Ejemplo",
    "items": [{"nombre": "Muzzarella", "precio": "$ 9.500"}, {"nombre": "Napolitana", "precio": "$ 11.000"}],
    "ejemplo": True,
}


def _meta(ruta):
    gen = imageio_ffmpeg.read_frames(str(ruta))
    meta = next(gen)
    gen.close()
    return meta


def test_reel_mp4_dimensiones_y_duracion(tmp_path):
    salida = render_reel("reel-demo", DATOS, 4, tmp_path / "reel.mp4")
    meta = _meta(salida)
    assert tuple(meta["size"]) == (1080, 1920)
    assert 3.9 <= meta["duration"] <= 4.1


def test_reel_moov_al_principio(tmp_path):
    salida = render_reel("reel-demo", DATOS, 3, tmp_path / "reel.mp4", fps=10)
    cabeza = salida.read_bytes()[:65536]
    assert b"moov" in cabeza
    assert b"mdat" not in cabeza or cabeza.index(b"moov") < cabeza.index(b"mdat")


def test_reel_con_audio(tmp_path):
    wav = tmp_path / "silencio.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(b"\x00\x00" * 44100 * 4)
    salida = render_reel("reel-demo", DATOS, 4, tmp_path / "reel.mp4", audio=wav, fps=10)
    meta = _meta(salida)
    assert meta.get("audio_codec")
    assert 3.9 <= meta["duration"] <= 4.2
