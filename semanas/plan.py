"""Atajos para armar piezas del plan de temporada (reel-lista, carrusel y placa sin casos inventados)."""
from .comun import MAS_WEB, fh


def reel(dia, hora, hashtags, titulo, acento, consejos, guion, texto, tiktok, fondo="oscuro", etiqueta="Checklist"):
    """consejos: 3 tuplas (titulo, detalle, dibujo). guion: lista de líneas."""
    return dict(
        fecha_hora=fh(dia, *hora), ejemplo=False, hashtags=hashtags,
        ficha={"plantilla": "reel-lista", "duracion_s": 28,
               "datos": {"etiqueta": etiqueta, "titulo": titulo, "acento": acento, "fondo": fondo,
                         "consejos": [{"titulo": t, "detalle": d, "dibujo": i} for t, d, i in consejos]}},
        guion=f"# {titulo}\n\n" + "\n".join(guion) + "\n",
        texto=texto + MAS_WEB, tiktok_texto=tiktok,
    )


def carrusel(dia, hora, hashtags, texto, tapa, acento, dibujo, pasos, fondo="claro", etiqueta="Consejo"):
    """pasos: lista de (titulo, cuerpo)."""
    slides = [{"etiqueta": etiqueta, "titulo": tapa, "acento": acento, "dibujo": dibujo, "fondo": fondo}]
    slides += [{"titulo": t, "cuerpo": c} for t, c in pasos]
    return dict(fecha_hora=fh(dia, *hora), hashtags=hashtags, texto=texto, slides=slides, ejemplo=False)


def placa(dia, hora, hashtags, texto, titulo, acento, dibujo, bajada, fondo="claro", etiqueta="Consejo"):
    return dict(fecha_hora=fh(dia, *hora), hashtags=hashtags, texto=texto, ejemplo=False,
                datos={"etiqueta": etiqueta, "titulo": titulo, "acento": acento, "dibujo": dibujo,
                       "bajada": bajada, "fondo": fondo})
