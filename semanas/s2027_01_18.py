"""Semana del 18/01/2027. Ejecutar con python -m semanas.s2027_01_18."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2027-01-23-sab-web-propia": dict(
        fecha_hora=fh("2027-01-23", 11, 0),
        hashtags=['paginaweb', 'negocioslocales'],
        texto='Si estás ordenando la web para arrancar el año, empezá por lo que alguien necesita saber antes de escribirte, comprar o reservar.' + MAS_WEB,
        slides=[{'etiqueta': 'Checklist',
          'titulo': 'Qué poner en la web de tu negocio',
          'acento': 'web',
          'dibujo': 'cartel',
          'fondo': 'oscuro'},
         {'titulo': 'Qué hacés',
          'cuerpo': 'Usá los nombres de los servicios o productos que la gente ya pide.'},
         {'titulo': 'Cuándo atendés',
          'cuerpo': 'Mostrá el horario habitual. Actualizalo cuando haya feriados, vacaciones o cambios de '
                    'temporada.'},
         {'titulo': 'Cómo te compran o reservan',
          'cuerpo': 'Dejá a mano el paso siguiente: ver la carta, pedir por WhatsApp o sacar un turno.'}],
        ejemplo=False,
    ),
}

PLACAS = {
    "2027-01-18-lun-stock-al-dia": dict(
        fecha_hora=fh("2027-01-18", 8, 30),
        hashtags=['comerciolocal', 'negocioslocales'],
        texto=('Si te quedaste sin un talle, sacalo de las opciones disponibles. Cuando repongas, actualizá el '
         'mismo lugar donde la gente mira antes de preguntar.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Marcá lo que se agotó',
         'acento': 'se agotó',
         'dibujo': 'cartel',
         'bajada': 'Revisá también talles y variantes.',
         'fondo': 'claro'},
    ),
    "2027-01-22-vie-retiro-instrucciones": dict(
        fecha_hora=fh("2027-01-22", 12, 30),
        hashtags=['pedidos', 'negocioslocales'],
        texto=('Si preparás pedidos para retirar, avisá cuándo pasar y qué dato usar para encontrar el pedido. '
         'Mandá ambas cosas en el mismo mensaje.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Dejá claras las instrucciones de retiro',
         'acento': 'retiro',
         'dibujo': 'pan',
         'bajada': 'Confirmá cuándo está listo y qué tiene que mostrar el cliente.',
         'fondo': 'claro'},
    ),
}

REELS = {
    "2027-01-20-mie-caso-desdechile": dict(
        fecha_hora=fh("2027-01-20", 20, 0),
        ejemplo=True,
        hashtags=['emprendedores', 'catalogoonline'],
        ficha={'plantilla': 'reel-demo',
         'duracion_s': 28,
         'datos': {'etiqueta': 'Reel · Caso',
                   'titulo': 'Lo que le faltaba a mi emprendimiento',
                   'acento': 'le faltaba',
                   'fondo': 'oscuro',
                   'negocio': 'Catálogo de ejemplo',
                   'items': [{'nombre': 'Remera lisa', 'precio': '$ 20.000'},
                             {'nombre': 'Buzo básico', 'precio': '$ 40.000'},
                             {'nombre': 'Auriculares inalámbricos', 'precio': '$ 30.000'}],
                   'cierre_titulo': 'Un catálogo y un botón para pedir.',
                   'cierre_bajada': 'Escribime por DM o entrá a galno.com.ar',
                   'subtitulos': [{'desde_ms': 0,
                                   'hasta_ms': 5000,
                                   'texto': 'Tuve un emprendimiento: DesdeChile.Ar'},
                                  {'desde_ms': 5000,
                                   'hasta_ms': 12000,
                                   'texto': 'Cada venta empezaba con «¿qué hay disponible?»'},
                                  {'desde_ms': 12000,
                                   'hasta_ms': 19000,
                                   'texto': 'Le faltaba un catálogo con lo disponible'},
                                  {'desde_ms': 19000, 'hasta_ms': 25500, 'texto': 'Y un botón para pedir'}],
                   'ejemplo': True}},
        guion=(
            '# Guion · 2026-11-19-jue-caso-desdechile\n'
            '\n'
            '[0-5 s] Te muestro lo que le faltaba a mi propio emprendimiento. Se llamaba DesdeChile.Ar: traíamos productos de Chile.\n'
            '[5-12 s] Los reels andaban bien, pero cada venta arrancaba igual: «¿qué hay disponible?», por mensaje, una y otra vez.\n'
            '[12-19 s] Hoy lo resolvería así: un catálogo con lo que hay y cuánto sale.\n'
            '[19-25 s] Y un botón para pedir por WhatsApp. El cliente llega sabiendo qué quiere.\n'
            '[25-28 s] Eso armo ahora para otros emprendimientos. Escribime por DM o entrá a galno punto com punto ar.\n'
        ),
        texto='Cada venta arrancaba con la misma pregunta: «¿qué hay disponible?». Así se puede resolver con un catálogo y un botón para pedir por WhatsApp.\n\nEl catálogo muestra un negocio de ejemplo. Las prendas, los accesorios de tecnología y los precios son inventados. Escribime por DM si querés armar tu catálogo.' + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
