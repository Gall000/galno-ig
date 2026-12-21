import pytest

from galno_ig.render import html_de


def test_dato_grande():
    html = html_de("carrusel", dict(dato="21,61 %", dato_texto="Más pedidos", fuente="Encuesta local"))
    assert "21,61 %" in html and "Más pedidos" in html
    assert '<span class="fuente">Encuesta local</span>' in html


def test_barras_porcentaje():
    barras = [dict(etiqueta="Local", valor=50.0), dict(etiqueta="Web", valor=21.61)]
    html = html_de("carrusel", dict(titulo="Pedidos", barras=barras, resaltar=0))
    assert "Pedidos" in html and "Local" in html and "Web" in html
    assert "50 %" in html and "21,61 %" in html
    assert html.count('class="barra resaltada"') == 1
    assert 'x="376.0"' in html  # 50 % de 720 + separación


@pytest.mark.parametrize("escala, extremo", [({}, 720), ({"maximo": 5000}, 360)])
def test_comparacion(escala, extremo):
    grupos = [dict(etiqueta="Envíos", a=1250.5, b=2500)]
    html = html_de("carrusel", dict(comparacion=grupos, series=["Mayo", "Junio"], unidad="kg", **escala))
    assert "Envíos" in html and "Mayo" in html and "Junio" in html
    assert "1.250,5 kg" in html and "2.500 kg" in html
    assert html.count('<svg class="barra') == 2
    assert f'19 {extremo}.0 21' in html
