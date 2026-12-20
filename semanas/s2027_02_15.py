"""Semana del 15/02/2027. Ejecutar con python -m semanas.s2027_02_15."""

from .comun import generar
from .plan import carrusel, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {
    "2027-02-19-vie-reporte-resenas": carrusel(
        "2027-02-19", (12, 30), ["resenas", "negocioslocales"],
        "Dato de BrightLocal (Local Consumer Review Survey 2024, 1.141 consumidores de Estados Unidos): el 75% "
        "lee reseñas siempre o con frecuencia. Más datos en galno.com.ar/reportes.",
        "3 de cada 4 leen reseñas antes de elegir", "reseñas", "etiqueta",
        [("75% las lee", "Siempre o con frecuencia, según BrightLocal 2024. Solo el 3% dice que nunca las lee."),
         ("Qué hacer", "Pedí una reseña a quien ya te compró y respondé las que lleguen."),
         ("Fuente", "BrightLocal, Local Consumer Review Survey 2024 (encuesta a consumidores de EE. UU.). "
                    "Más en galno.com.ar/reportes.")],
        fondo="oscuro", etiqueta="Reporte",
    ),
}
PLACAS = {}
REELS = {
    "2027-02-15-lun-heladeria-clima": reel(
        "2027-02-15", (20, 0), ["heladeria", "negocioslocales"],
        "Heladería: hoy hace calor, ¿lo sabe tu gente?", "calor",
        [("Publicá en el día", "Una historia con el sabor del día y la hora de cierre.", "taza"),
         ("Armá promos de fin de semana", "Combiná potes o postres para compartir.", "etiqueta"),
         ("Anotá pedidos de delivery", "Pedí dirección y hora en un solo mensaje.", "servilleta")],
        ["Cuando sube la temperatura, sube la demanda de helado, pero hay que avisar que estás abierto.",
         "Publicá una historia con el sabor del día y la hora de cierre.",
         "Armá combos de fin de semana para compartir.",
         "Y si hacés envíos, pedí dirección y hora en un solo mensaje.",
         "Los días de calor son pocos: aprovechalos.", FIN],
        "Heladerías en días de calor: una historia diaria con el sabor y el horario, combos de fin de semana y pedidos ordenados.",
        "Día de calor = día de helado. 3 cosas para que tu heladería no se pierda la demanda. #heladeria #calor #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-02-17-mie-libreria-listas": reel(
        "2027-02-17", (20, 0), ["libreria", "vueltaaclases"],
        "Lista de útiles sin enloquecerte", "útiles",
        [("Recibí la lista por foto", "Que la familia mande la foto por WhatsApp.", "servilleta"),
         ("Respondé con lo que hay", "Decí qué tenés y qué podés pedir.", "etiqueta"),
         ("Dejá todo armado", "Preparalo antes de que pasen a buscarlo.", "pan")],
        ["¿Tenés librería? Estas semanas te llegan listas de útiles de todos los grados.",
         "Pedí que manden la lista en foto por WhatsApp.",
         "Contestá con lo que tenés y lo que podés conseguir.",
         "Dejá el pedido armado, para que lo retiren sin esperar.",
         "Menos cola, menos errores y familias contentas.", FIN],
        "Librerías: pedí la lista de útiles por foto, respondé qué tenés y dejá el pedido armado para retirar.",
        "Listas de útiles sin caos: foto por WhatsApp, respuesta clara y pedido armado. #libreria #vueltaaclases #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-02-20-sab-comercio-cerca-escuela": reel(
        "2027-02-20", (11, 0), ["negocioslocales", "vueltaaclases"],
        "Tu negocio está cerca de una escuela", "escuela",
        [("Revisá tu horario", "Tené abierto en entrada y salida de clases.", "reloj"),
         ("Publicá tu oferta escolar", "Meriendas, copias, útiles o uniformes.", "etiqueta"),
         ("Poné tu dirección clara", "Indicá la cuadra y una referencia.", "cartel")],
        ["Si tu negocio está cerca de una escuela, marzo te cambia el movimiento.",
         "Revisá que tu horario cubra la entrada y la salida de clases.",
         "Publicá qué ofrecés para la vuelta: meriendas, copias, útiles, uniformes.",
         "Y poné tu dirección con una referencia clara.",
         "Así te encuentran las familias nuevas del barrio.", FIN],
        "Si tu negocio está cerca de una escuela: ajustá el horario, publicá lo que ofrecés para la vuelta y dejá clara tu dirección.",
        "Negocio cerca de una escuela? Ajustá horario y oferta para la vuelta a clases. #vueltaaclases #negocioslocales",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
