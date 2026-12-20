"""Semana del 01/03/2027. Ejecutar con python -m semanas.s2027_03_01."""

from .comun import generar
from .plan import placa, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {}
PLACAS = {
    "2027-03-05-vie-reporte-internet": placa(
        "2027-03-05", (12, 30), ["paginaweb", "negocioslocales"],
        "Dato del INDEC (Acceso y uso de TIC, EPH, cuarto trimestre de 2021, 31 aglomerados urbanos): el 87,2% de "
        "la población de 4 años y más usa internet. Más en galno.com.ar/reportes.",
        "87,2% de la población urbana usa internet", "87,2%", "cartel",
        "Fuente: INDEC, EPH, 4.º trimestre 2021, 31 aglomerados. Más en galno.com.ar/reportes",
        fondo="oscuro", etiqueta="Reporte",
    ),
}
REELS = {
    "2027-03-01-lun-libreria-primera-semana": reel(
        "2027-03-01", (20, 0), ["libreria", "vueltaaclases"],
        "Primera semana de clases", "clases",
        [("Reforzá lo que se agota", "Cuadernos, lápices y forros.", "pan"),
         ("Avisá si tenés envíos", "Decí zonas y horarios.", "cartel"),
         ("Atendé rápido", "Pedí la lista y respondé con el total.", "reloj")],
        ["Estos días son de los más fuertes del año para una librería.",
         "Revisá qué se agota primero: cuadernos, lápices, forros.",
         "Avisá si hacés envíos y en qué horarios.",
         "Y pedí siempre la lista completa, así respondés una sola vez.",
         "Si lo resolvés bien ahora, esos clientes vuelven.", FIN],
        "Primera semana de clases en una librería: reforzá lo que se agota, avisá cómo entregás y respondé con la lista completa.",
        "Primera semana de clases en tu librería: stock, envíos y respuestas ordenadas. #libreria #vueltaaclases #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-03-03-mie-heladeria-baja": reel(
        "2027-03-03", (20, 0), ["heladeria", "negocioslocales"],
        "Heladería: temporada baja", "baja",
        [("Sumá postres y cafetería", "Productos que se piden con frío.", "taza"),
         ("Cuidá el horario", "Abrí cuando hay gente, no por costumbre.", "reloj"),
         ("Armá pedidos anticipados", "Tortas y postres por encargo.", "servilleta")],
        ["Cuando baja el calor, baja el helado. Pero tu local puede seguir vendiendo.",
         "Sumá postres, café o algo que se pida con frío.",
         "Ajustá el horario: abrí cuando hay gente.",
         "Y ofrecé tortas y postres por encargo, con un mensaje de WhatsApp.",
         "Con pocos cambios, la temporada baja se lleva mejor.", FIN],
        "Heladerías en temporada baja: sumá productos para el frío, ajustá el horario y ofrecé postres por encargo.",
        "Heladería en temporada baja: 3 ideas para seguir vendiendo cuando refresca. #heladeria #temporadabaja #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-03-06-sab-gastronomia-almuerzos": reel(
        "2027-03-06", (11, 0), ["gastronomia", "pedidosporwhatsapp"],
        "Vuelven los almuerzos de oficina", "almuerzos",
        [("Publicá el menú del día", "Con horario de retiro o envío.", "servilleta"),
         ("Cortá a tu hora límite", "Decí hasta cuándo tomás pedidos.", "reloj"),
         ("Armá combos simples", "Plato, bebida y postre en una opción.", "pizza")],
        ["En marzo vuelve la rutina y los almuerzos de oficina.",
         "Publicá el menú del día con el horario de retiro.",
         "Poné una hora límite para los pedidos.",
         "Y armá combos simples: plato, bebida y postre en una sola opción.",
         "Un mensaje claro a las 10 y el mediodía sale ordenado.", FIN],
        "Almuerzos de oficina: menú del día con horario de retiro, hora límite para pedir y combos simples.",
        "Vuelven los almuerzos de oficina: menú del día, hora límite y combos simples. #gastronomia #almuerzo #negocioslocales",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
