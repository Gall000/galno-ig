"""Semana del 01/02/2027. Ejecutar con python -m semanas.s2027_02_01."""

from .comun import generar
from .plan import carrusel, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {
    "2027-02-05-vie-carnaval-horarios": carrusel(
        "2027-02-05", (12, 30), ["horarios", "negocioslocales"],
        "El lunes 8 y el martes 9 de febrero son feriados de Carnaval. Avisá hoy si abrís, si cerrás o si tenés "
        "horario reducido.",
        "Carnaval: avisá tus horarios", "avisá", "cartel",
        [("Decidí qué día abrís", "Lunes 8 y martes 9 son feriados. Definí si abrís, si cerrás o si cambiás el horario."),
         ("Avisalo en los tres lugares", "Google, la bio de Instagram y el estado de WhatsApp tienen que decir lo mismo."),
         ("Contá cuándo volvés", "Poné el día y la hora de reapertura para que nadie te escriba de más.")],
    ),
}
PLACAS = {}
REELS = {
    "2027-02-01-lun-vuelta-vacaciones": reel(
        "2027-02-01", (20, 0), ["negocioslocales", "emprendedores"],
        "Volviste de vacaciones", "vacaciones",
        [("Sacá el aviso de cierre", "Borrá el mensaje de ausencia y la historia vieja.", "cartel"),
         ("Actualizá el horario", "Revisá Google y la bio de Instagram.", "reloj"),
         ("Mostrá que ya estás", "Subí una historia con novedades de la semana.", "etiqueta")],
        ["¿Volviste de vacaciones? Antes de abrir, hacé tres cosas.",
         "Uno: sacá el aviso de cierre del WhatsApp y de Instagram, para que nadie crea que seguís afuera.",
         "Dos: revisá el horario en Google y en la bio.",
         "Tres: subí una historia que diga que ya estás atendiendo, con alguna novedad.",
         "Diez minutos, y arrancás febrero ordenado.", FIN],
        "Si volviste de vacaciones, sacá el aviso de cierre, revisá el horario en Google y mostrá en una historia que ya estás atendiendo.",
        "Volviste de vacaciones? 3 cosas para hacer antes de abrir. Guardalo para el lunes. #negocioslocales #emprendedores",
    ),
    "2027-02-03-mie-heladeria-calor": reel(
        "2027-02-03", (20, 0), ["heladeria", "negocioslocales"],
        "Heladería en plena temporada", "temporada",
        [("Mostrá los sabores de hoy", "Foto del día, aunque sea desde el celular.", "etiqueta"),
         ("Dejá claro el horario", "En verano cambia: poné hasta qué hora abrís.", "reloj"),
         ("Facilitá el pedido", "Un botón de WhatsApp para pedir el kilo o el postre.", "servilleta")],
        ["¿Tenés heladería? Febrero es temporada alta, y se gana o se pierde en lo simple.",
         "Mostrá los sabores del día con una foto. Aunque sea del celular.",
         "Poné el horario de verano en Google y en Instagram: la gente busca helado de noche.",
         "Y dejá un botón de WhatsApp para pedir el kilo o un postre.",
         "Con la fila, no hay tiempo de responder lo mismo cien veces.", FIN],
        "Para heladerías en temporada alta: sabores del día con foto, horario de verano visible y un botón de WhatsApp para pedidos.",
        "Heladería en temporada alta: sabores del día, horario de verano y pedido por WhatsApp. #heladeria #verano #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-02-06-sab-libreria-vuelta-clases": reel(
        "2027-02-06", (11, 0), ["libreria", "vueltaaclases"],
        "Librerías: ya empiezan las listas", "listas",
        [("Armá un combo por grado", "Juntá lo que más se pide en una sola lista.", "etiqueta"),
         ("Publicá qué tenés en stock", "Evitá las consultas de «¿tenés esto?».", "pan"),
         ("Avisá el horario de marzo", "Las familias vienen después del colegio.", "reloj")],
        ["¿Tenés librería? En febrero llegan las listas de útiles.",
         "Armá combos por grado con lo que más se pide.",
         "Publicá qué tenés en stock, así evitás cien consultas de «¿tenés esto?».",
         "Y avisá el horario de marzo: muchas familias vienen después del colegio.",
         "Lo que ordenás ahora, lo vas a agradecer en la primera semana de clases.", FIN],
        "Librerías: armá combos por grado, publicá el stock y avisá el horario de marzo antes de que lleguen las listas.",
        "Librerías: antes de la vuelta a clases, ordená combos por grado y stock. #libreria #vueltaaclases #negocioslocales",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
