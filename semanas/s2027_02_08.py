"""Semana del 08/02/2027. Ejecutar con python -m semanas.s2027_02_08."""

from .comun import generar
from .plan import placa, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {}
PLACAS = {
    "2027-02-12-vie-auditoria-gratis-pagina": placa(
        "2027-02-12", (12, 30), ["paginaweb", "negocioslocales"],
        "¿Tenés página o perfil y no sabés si funciona? Pedí la auditoría gratis: miramos tu página o tu perfil "
        "y te decimos qué mejorar. Pedila en galno.com.ar.",
        "Auditoría gratis de tu página o perfil", "Auditoría gratis", "cartel",
        "Miramos tu página o perfil y te contamos qué mejorar. Pedila en galno.com.ar",
        fondo="oscuro", etiqueta="Auditoría",
    ),
}
REELS = {
    "2027-02-08-lun-gastronomia-finde-largo": reel(
        "2027-02-08", (20, 0), ["gastronomia", "negocioslocales"],
        "Finde largo de Carnaval", "Carnaval",
        [("Confirmá el horario", "Avisá hoy si abrís mañana, martes 9.", "reloj"),
         ("Armá un menú corto", "Menos platos, menos demora y menos errores.", "servilleta"),
         ("Pedí reservas por mensaje", "Anotá nombre, cantidad y hora.", "cartel")],
        ["¿Tenés un local de comidas? Este finde largo se llena y se desordena.",
         "Confirmá hoy el horario del martes 9, que también es feriado.",
         "Armá un menú corto: menos platos, menos demora.",
         "Y si tomás reservas, pedí siempre nombre, cantidad de personas y hora.",
         "Con eso, el servicio sale más tranquilo.", FIN],
        "Gastronomía en finde largo de Carnaval: confirmá el horario del martes 9, armá un menú corto y pedí nombre, cantidad y hora al reservar.",
        "Finde largo de Carnaval en tu local de comidas: horario, menú corto y reservas ordenadas. #gastronomia #carnaval #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-02-10-mie-indumentaria-cambio-temporada": reel(
        "2027-02-10", (20, 0), ["indumentaria", "tiendaderopa"],
        "Se acaba el verano en tu local", "verano",
        [("Contá qué te queda", "Mostrá los talles y colores que siguen en stock.", "etiqueta"),
         ("Separá lo que sale", "Poné primero lo de verano que querés liquidar.", "tijera"),
         ("Anticipá el otoño", "Avisá que ya viene la ropa de entretiempo.", "cartel")],
        ["¿Tenés tienda de ropa? Se termina el verano y empieza el cambio de temporada.",
         "Mostrá qué talles y colores te quedan de verano.",
         "Poné adelante lo que querés que salga primero.",
         "Y avisá que ya llega la ropa de entretiempo, para que te sigan.",
         "Ordenar el stock a tiempo evita que se te acumule.", FIN],
        "Cambio de temporada en indumentaria: mostrá el stock de verano que queda, destacá lo que querés que salga y anticipá el otoño.",
        "Fin de temporada en tu tienda de ropa: mostrá stock, destacá lo que sale y anticipá el otoño. #indumentaria #modaargentina #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-02-13-sab-san-valentin": reel(
        "2027-02-13", (11, 0), ["sanvalentin", "negocioslocales"],
        "Mañana es San Valentín", "San Valentín",
        [("Mostrá ideas de regalo", "Armá una selección con productos que ya tenés.", "etiqueta"),
         ("Avisá hasta cuándo recibís pedidos", "Decí la hora límite y cómo retirar.", "reloj"),
         ("Hacé fácil el pedido", "Una sola consulta por WhatsApp alcanza.", "servilleta")],
        ["Mañana es San Valentín, y mucha gente deja el regalo para último momento.",
         "Mostrá una selección corta con lo que ya tenés.",
         "Avisá hasta qué hora recibís pedidos y cómo se retira.",
         "Y que pedir sea fácil: una sola consulta por WhatsApp.",
         "Así el que llega tarde también te elige.", FIN],
        "San Valentín: armá una selección corta de regalos, avisá hasta cuándo tomás pedidos y facilitá la consulta por WhatsApp.",
        "San Valentín mañana: 3 cosas para vender más sin vueltas. #sanvalentin #regalos #negocioslocales",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
