"""Semana del 22/02/2027. Ejecutar con python -m semanas.s2027_02_22."""

from .comun import generar
from .plan import carrusel, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {
    "2027-02-26-vie-auditoria-gratis-instagram": carrusel(
        "2027-02-26", (12, 30), ["instagram", "negocioslocales"],
        "Pedí la auditoría gratis de tu perfil de Instagram: revisamos bio, link, destacadas y publicaciones fijadas. "
        "Pedila en galno.com.ar.",
        "Auditoría gratis de tu perfil", "Auditoría gratis", "cartel",
        [("Revisamos tu bio", "Qué hacés, dónde estás y cómo escribirte, en pocas líneas."),
         ("Miramos el link y las destacadas", "Que lleven a lo que el cliente busca."),
         ("Te contamos qué mejorar", "Pedila en galno.com.ar o escribime por DM.")],
        fondo="oscuro", etiqueta="Auditoría",
    ),
}
PLACAS = {}
REELS = {
    "2027-02-22-lun-indumentaria-otono": reel(
        "2027-02-22", (20, 0), ["indumentaria", "tiendaderopa"],
        "Llega la ropa de otoño", "otoño",
        [("Subí lo nuevo de a poco", "Una prenda por día mantiene el perfil activo.", "etiqueta"),
         ("Poné talles y colores", "Así no te preguntan lo mismo.", "tijera"),
         ("Armá un catálogo ordenado", "Un solo lugar para mirar todo.", "cartel")],
        ["Marzo es entretiempo y la gente empieza a mirar ropa de otoño.",
         "Subí lo nuevo de a poco, una prenda por día.",
         "Poné talles y colores en cada publicación.",
         "Y tené un catálogo ordenado, un solo lugar para mirar todo.",
         "Así el cliente compara sin tener que preguntarte.", FIN],
        "Ropa de otoño: subí una prenda por día, con talles y colores, y tené un catálogo ordenado.",
        "Llega el otoño a tu tienda: una prenda por día, talles y colores a la vista. #indumentaria #otoño #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-02-24-mie-gastronomia-menu-otono": reel(
        "2027-02-24", (20, 0), ["gastronomia", "negocioslocales"],
        "Cambiá el menú con la temporada", "menú",
        [("Sumá platos de olla", "Con el fresco se piden más platos calientes.", "servilleta"),
         ("Sacá lo que no se vende", "Un menú corto se prepara más rápido.", "tijera"),
         ("Actualizá la carta online", "Que coincida con lo que servís.", "cartel")],
        ["Cuando refresca, cambia lo que la gente pide.",
         "Sumá platos calientes y de olla.",
         "Sacá lo que casi no se vende: un menú corto sale más rápido.",
         "Y actualizá tu carta online para que coincida con lo que servís.",
         "Así evitás explicar «eso ya no lo tenemos».", FIN],
        "Menú de temporada: sumá platos calientes, sacá lo que no se vende y actualizá la carta online.",
        "El menú también cambia con la temporada. 3 ajustes simples para tu local. #gastronomia #menudeldia #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-02-27-sab-preparar-marzo": reel(
        "2027-02-27", (11, 0), ["negocioslocales", "emprendedores"],
        "Prepará marzo antes de que empiece", "marzo",
        [("Anotá los feriados", "Miércoles 24 es feriado y jueves 25 es día no laborable.", "reloj"),
         ("Definí tu horario", "Avisalo en Google y en tu bio.", "cartel"),
         ("Planificá tus publicaciones", "Elegí tres temas para el mes.", "etiqueta")],
        ["Marzo trae vuelta a clases, Día de la Mujer y Semana Santa.",
         "Anotá los feriados: el miércoles 24 es feriado y el jueves 25 es día no laborable.",
         "Definí tu horario y avisalo en Google y en tu bio.",
         "Y elegí tres temas para publicar durante el mes.",
         "Media hora ahora te ahorra desorden después.", FIN],
        "Antes de que arranque marzo: anotá los feriados, definí tu horario y elegí tres temas para publicar.",
        "Marzo trae feriados y vuelta a clases. Prepará tu negocio en media hora. #negocioslocales #emprendedores #marzo",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
