"""Semana del 25/01/2027. Ejecutar con python -m semanas.s2027_01_25."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2027-01-29-vie-respuestas-rapidas": dict(
        fecha_hora=fh("2027-01-29", 12, 30),
        hashtags=['whatsappbusiness', 'negocioslocales'],
        texto=('Si volvés a escribir lo mismo todos los días, guardá una respuesta rápida y adaptala antes de '
         'mandarla.'),
        slides=[{'etiqueta': 'Checklist',
          'titulo': 'Prepará tus respuestas rápidas',
          'acento': 'respuestas rápidas',
          'dibujo': 'servilleta',
          'fondo': 'claro'},
         {'titulo': 'Buscá las preguntas que se repiten',
          'cuerpo': 'Revisá qué te consultan más: horario, cómo pedir o cuándo retirar.'},
         {'titulo': 'Escribí una respuesta corta',
          'cuerpo': 'Dejá lo importante en la primera línea. Si hay un link, probalo antes de guardarlo.'},
         {'titulo': 'Revisá antes de enviar',
          'cuerpo': 'Leé la consulta y adaptá la respuesta. Actualizá el texto si cambian los horarios o las '
                    'condiciones.'}],
        ejemplo=False,
    ),
}

PLACAS = {
    "2027-01-25-lun-agenda-febrero": dict(
        fecha_hora=fh("2027-01-25", 8, 30),
        hashtags=['turnos', 'negocioslocales'],
        texto=('Antes de compartir disponibilidad, anotá feriados, licencias y cambios de horario. Compará esos '
         'bloqueos con los turnos que ya confirmaste.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Revisá la agenda antes de abrir febrero',
         'acento': 'febrero',
         'dibujo': 'reloj',
         'bajada': 'Bloqueá los días en que no atendés y revisá los turnos ya tomados.',
         'fondo': 'claro'},
    ),
    "2027-01-30-sab-revision-fin-enero": dict(
        fecha_hora=fh("2027-01-30", 11, 0),
        hashtags=['horarios', 'negocioslocales'],
        texto=('Si en febrero volvés a tu horario habitual, actualizá los tres lugares. Abrilos desde el celular y '
         'comprobá que digan lo mismo.'),
        datos={'etiqueta': 'Checklist',
         'titulo': 'Cerrá enero con tus horarios al día',
         'acento': 'horarios al día',
         'dibujo': 'cartel',
         'bajada': 'Revisá Google, la bio de Instagram y el mensaje de WhatsApp.',
         'fondo': 'oscuro'},
    ),
}

REELS = {
    "2027-01-27-mie-menu-rotiseria": dict(
        fecha_hora=fh("2027-01-27", 20, 0),
        ejemplo=True,
        hashtags=['rotiseria', 'pedidosporwhatsapp'],
        ficha={'plantilla': 'reel-demo',
         'duracion_s': 29,
         'datos': {'etiqueta': 'Demo',
                   'titulo': 'Mostrá el menú de hoy',
                   'acento': 'menú de hoy',
                   'fondo': 'claro',
                   'negocio': 'Rotisería del Barrio',
                   'enlace': 'Menú de hoy',
                   'retiro': '20:30',
                   'items': [{'nombre': 'Milanesa con puré',
                              'precio': '$ 8.900',
                              'dibujo': 'servilleta',
                              'cantidad': 2},
                             {'nombre': 'Tarta de verdura', 'precio': '$ 6.800', 'dibujo': 'pan'}],
                   'ejemplo': True}},
        guion=('# Rotisería, menú del día\n'
         '\n'
         '¿Tenés rotisería y todos los días te preguntan qué hay de menú? Mirá.\n'
         'El cliente entra al link y ve el menú de hoy, con fotos y precios.\n'
         'Elige: dos milanesas con puré y una tarta de verdura.\n'
         'Toca «Pedir por WhatsApp», y a vos te llega el pedido escrito, con el horario de retiro.\n'
         'Y el menú lo cambiás a la mañana, en dos minutos.\n'
         'Si tenés rotisería, escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Mostrá el menú del día y recibí el pedido escrito con el horario de retiro. Las opciones y '
         'los precios de esta rotisería son de ejemplo.') + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
