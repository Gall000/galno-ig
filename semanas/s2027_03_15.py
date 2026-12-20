"""Semana del 15/03/2027. Ejecutar con python -m semanas.s2027_03_15."""

from .comun import generar
from .plan import placa, reel

FIN = "Si querés una mano, escribime por DM o entrá a galno punto com punto ar."

CARRUSELES = {}
PLACAS = {
    "2027-03-19-vie-reporte-google": placa(
        "2027-03-19", (12, 30), ["resenas", "negocioslocales"],
        "Datos de BrightLocal (Local Consumer Review Survey 2024, 1.141 consumidores de Estados Unidos): el 81% usa "
        "Google para leer reseñas y el 71% no consideraría un negocio con menos de 3 estrellas. Más en galno.com.ar/reportes.",
        "81% lee reseñas en Google", "81%", "etiqueta",
        "Y el 71% no elegiría un negocio con menos de 3 estrellas. BrightLocal 2024, consumidores de EE. UU.",
        fondo="oscuro", etiqueta="Reporte",
    ),
}
REELS = {
    "2027-03-15-lun-libreria-fotocopias": reel(
        "2027-03-15", (20, 0), ["libreria", "negocioslocales"],
        "Librería: tu servicio de copias", "copias",
        [("Publicá qué ofrecés", "Copias, impresiones, encuadernado.", "pan"),
         ("Recibí archivos por mensaje", "Pedí formato, cantidad y hora.", "servilleta"),
         ("Avisá cuándo está listo", "Un mensaje corto y listo.", "reloj")],
        ["Muchas librerías hacen copias e impresiones, pero poca gente lo sabe.",
         "Publicá qué ofrecés: copias, impresiones, encuadernado.",
         "Pedí el archivo por mensaje, con formato, cantidad y hora.",
         "Y avisá cuándo está listo.",
         "Es un servicio que trae gente todos los días.", FIN],
        "Librerías: publicá el servicio de copias e impresiones, pedí formato y cantidad por mensaje y avisá cuándo está listo.",
        "Librería con servicio de copias? Contalo y pedí los datos por mensaje. #libreria #negocioslocales #copias",
        etiqueta="Temporada",
    ),
    "2027-03-17-mie-gastronomia-pascuas": reel(
        "2027-03-17", (20, 0), ["gastronomia", "pascuas"],
        "Pascuas: pedidos anticipados", "anticipados",
        [("Definí qué ofrecés", "Huevos, roscas o menú especial.", "pan"),
         ("Poné fecha límite", "Decí hasta cuándo se encarga.", "reloj"),
         ("Anotá cada pedido", "Nombre, producto y día de retiro.", "servilleta")],
        ["Pascuas es el domingo 28, y los pedidos se hacen con anticipación.",
         "Definí qué ofrecés: huevos, roscas o un menú especial.",
         "Poné una fecha límite para encargar.",
         "Y anotá cada pedido con nombre, producto y día de retiro.",
         "Así producís lo justo y evitás sobrantes.", FIN],
        "Pascuas es el domingo 28 de marzo: definí qué ofrecés, poné fecha límite para encargar y anotá cada pedido.",
        "Pascuas es el 28 de marzo: pedidos anticipados sin caos. #pascuas #gastronomia #negocioslocales",
        etiqueta="Temporada",
    ),
    "2027-03-20-sab-heladeria-baja-2": reel(
        "2027-03-20", (11, 0), ["heladeria", "negocioslocales"],
        "Heladería: cuidá a los clientes fieles", "fieles",
        [("Pedí reseñas", "Quien ya te compró puede recomendarte.", "etiqueta"),
         ("Avisá cambios de horario", "Cada cambio, en Google y bio.", "reloj"),
         ("Anunciá lo nuevo", "Sabores de otoño o postres.", "taza")],
        ["En temporada baja, los clientes fieles son los que sostienen el local.",
         "Pedí reseñas a quienes ya te compraron.",
         "Avisá cada cambio de horario en Google y en tu bio.",
         "Y anunciá lo nuevo: sabores de otoño o postres.",
         "Cuando vuelva el calor, vas a empezar con ventaja.", FIN],
        "Heladerías en temporada baja: pedí reseñas, avisá los cambios de horario y anunciá novedades de otoño.",
        "Temporada baja en la heladería: cuidá a quienes ya te eligen. #heladeria #temporadabaja #negocioslocales",
        etiqueta="Temporada",
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS, video=False)


if __name__ == "__main__":
    main()
