"""Semana del 08/03/2027. Ejecutar con python -m semanas.s2027_03_08."""

from .comun import generar
from .plan import carrusel, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {
    "2027-03-12-vie-auditoria-gratis-web": carrusel(
        "2027-03-12", (12, 30), ["paginaweb", "negocioslocales"],
        "Pedí la auditoría gratis de la página de tu negocio: vemos si carga bien en el celular, si tiene horarios, "
        "dirección y botón de WhatsApp. Pedila en galno.com.ar.",
        "Auditoría gratis de tu página", "Auditoría gratis", "cartel",
        [("¿Se ve bien en el celular?", "La mayoría te mira desde el teléfono."),
         ("¿Tiene lo básico?", "Horarios, dirección, qué hacés y un botón de WhatsApp."),
         ("¿Te encuentran en Google?", "Revisamos nombre, datos y cómo aparecés."),
         ("Pedila gratis", "Entrá a galno.com.ar o escribime por DM.")],
        fondo="oscuro", etiqueta="Auditoría",
    ),
}
PLACAS = {}
REELS = {
    "2027-03-08-lun-dia-de-la-mujer": reel(
        "2027-03-08", (20, 0), ["diadelamujer", "emprendedoras"],
        "Día de la Mujer, más que un saludo", "más que un saludo",
        [("Mostrá a quien trabaja con vos", "Contá su rol, sin frases hechas.", "etiqueta"),
         ("Sumá productos de emprendedoras", "Si trabajás con ellas, nombralas.", "pan"),
         ("Ofrecé algo útil", "Un beneficio concreto vale más que un afiche.", "cartel")],
        ["Hoy es el Día de la Mujer. Un saludo con imagen genérica pasa desapercibido.",
         "Contá quién trabaja con vos y qué hace.",
         "Si vendés productos de emprendedoras, nombralas.",
         "Y si ofrecés algo, que sea concreto, con condiciones claras.",
         "Eso se recuerda más que un afiche.", FIN],
        "Día de la Mujer: contá quién trabaja con vos, nombrá a las emprendedoras con las que trabajás y ofrecé algo concreto.",
        "Día de la Mujer: menos afiche, más acciones concretas para tu negocio. #diadelamujer #emprendedoras #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-03-10-mie-indumentaria-entretiempo": reel(
        "2027-03-10", (20, 0), ["indumentaria", "tiendaderopa"],
        "Entretiempo en tu tienda", "entretiempo",
        [("Mostrá combinaciones", "Un look armado vende más que una prenda sola.", "etiqueta"),
         ("Poné el stock por talle", "Que se vea qué queda.", "tijera"),
         ("Organizá los cambios", "Decí hasta cuándo y cómo.", "reloj")],
        ["El entretiempo es una buena época para vender en capas.",
         "Mostrá combinaciones: un look armado vende más que una prenda sola.",
         "Poné el stock por talle, para que se vea qué queda.",
         "Y avisá cómo y hasta cuándo se aceptan cambios.",
         "Eso reduce consultas y malentendidos.", FIN],
        "Entretiempo en indumentaria: mostrá looks armados, publicá el stock por talle y aclará las condiciones de cambio.",
        "Entretiempo en tu tienda de ropa: looks armados, stock por talle y cambios claros. #indumentaria #entretiempo #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-03-13-sab-semana-santa-aviso": reel(
        "2027-03-13", (11, 0), ["negocioslocales", "emprendedores"],
        "Semana Santa: los feriados llegan", "feriados",
        [("Mirá el calendario", "Mié 24 feriado, jue 25 no laborable, vie 26 feriado.", "reloj"),
         ("Definí tus días", "Decidí qué abrís y qué cerrás.", "cartel"),
         ("Avisá con tiempo", "Una semana antes es lo ideal.", "etiqueta")],
        ["Semana Santa viene con feriados: el miércoles 24, el viernes 26, y el jueves 25 es día no laborable.",
         "Definí qué días abrís y cuáles cerrás.",
         "Y avisá con una semana de anticipación, en Google, en Instagram y en WhatsApp.",
         "Así nadie llega a una persiana baja.", FIN],
        "Semana Santa: miércoles 24 y viernes 26 son feriados, jueves 25 es no laborable. Definí tus días y avisá con tiempo.",
        "Semana Santa 2027: miércoles 24 y viernes 26 feriados, jueves 25 no laborable. Avisá tus horarios. #semanasanta #negocioslocales",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
