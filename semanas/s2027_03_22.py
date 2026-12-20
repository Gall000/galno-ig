"""Semana del 22/03/2027. Ejecutar con python -m semanas.s2027_03_22."""

from .comun import generar
from .plan import carrusel, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {
    "2027-03-26-vie-pascuas-horarios": carrusel(
        "2027-03-26", (12, 30), ["pascuas", "negocioslocales"],
        "Hoy es feriado por Viernes Santo y el domingo 28 es Pascua. Revisá que tus horarios estén al día en "
        "Google, Instagram y WhatsApp.",
        "Pascuas: dejá tus horarios claros", "horarios", "reloj",
        [("Hoy es feriado", "Viernes 26 es feriado y el domingo 28 es Pascua."),
         ("Decí qué abrís", "Sábado 27 y domingo 28: horario o cerrado."),
         ("Avisá cuándo volvés", "Poné el día y la hora de vuelta a la atención.")],
    ),
}
PLACAS = {}
REELS = {
    "2027-03-22-lun-semana-santa": reel(
        "2027-03-22", (20, 0), ["semanasanta", "negocioslocales"],
        "Esta semana tiene pocos días hábiles", "pocos días",
        [("Mié 24 es feriado", "Día de la Memoria, no se trabaja.", "cartel"),
         ("Jue 25 no laborable", "Cada negocio decide si abre.", "reloj"),
         ("Vie 26 es feriado", "Es Viernes Santo.", "etiqueta")],
        ["Esta semana tiene pocos días hábiles: hoy y mañana trabajás normal.",
         "El miércoles 24 es feriado, el jueves 25 es no laborable y el viernes 26 es feriado.",
         "Definí qué abrís y avisalo hoy mismo.",
         "Si tenés pedidos para Pascuas, cerrá la lista antes del miércoles.", FIN],
        "Semana Santa: miércoles 24 y viernes 26 feriados, jueves 25 no laborable. Avisá tus horarios hoy.",
        "Esta semana es corta: feriados el miércoles y viernes, y jueves no laborable. Avisá tus horarios. #semanasanta #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-03-24-mie-pascuas-pedidos": reel(
        "2027-03-24", (20, 0), ["pascuas", "gastronomia"],
        "Último aviso para Pascuas", "Pascuas",
        [("Cerrá los pedidos", "Poné hora límite hoy.", "reloj"),
         ("Confirmá el retiro", "Decí día y franja horaria.", "pan"),
         ("Dejá todo escrito", "Un mensaje con los datos de cada pedido.", "servilleta")],
        ["Pascuas es el domingo, y quedan pocos días.",
         "Cerrá los pedidos con una hora límite clara.",
         "Confirmá el retiro: día y franja horaria.",
         "Y mandá a cada cliente un mensaje con los datos de su pedido.",
         "Así el fin de semana largo sale tranquilo.", FIN],
        "Último aviso para Pascuas: cerrá los pedidos, confirmá el retiro y mandá a cada cliente un mensaje con los datos.",
        "Pascuas este domingo: cerrá pedidos, confirmá retiros y avisá a tus clientes. #pascuas #gastronomia #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-03-27-sab-despues-de-pascuas": reel(
        "2027-03-27", (11, 0), ["negocioslocales", "emprendedores"],
        "Después de Pascuas, volvé ordenado", "ordenado",
        [("Revisá lo que quedó", "Pedidos pendientes y mensajes sin contestar.", "servilleta"),
         ("Actualizá el horario", "Que Google diga lo mismo que vos.", "reloj"),
         ("Planificá abril", "Anotá fechas y novedades.", "etiqueta")],
        ["Pasó el finde largo y vuelve la rutina.",
         "Revisá pedidos pendientes y mensajes sin contestar.",
         "Actualizá tu horario para que Google diga lo mismo que vos.",
         "Y planificá abril: fechas, novedades y qué querés publicar.",
         "Arrancar ordenado cambia toda la semana.", FIN],
        "Después del finde largo: revisá pedidos pendientes, actualizá el horario y planificá abril.",
        "Volvé del finde largo con tu negocio ordenado: pendientes, horarios y plan de abril. #negocioslocales #emprendedores #abril",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
