"""Semana del 25/01/2027. Ejecutar con python -m semanas.s2027_01_25."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2027-01-27-mie-servicio-turnos": dict(
        fecha_hora=fh("2027-01-27", 20, 0),
        hashtags=['turnosonline', 'barberia', 'negocioslocales'],
        texto='Servicio de la semana: turnos online.\n\nPara barberías, peluquerías, centros de estética, talleres y consultorios: el cliente ve los horarios libres y reserva solo, sin ida y vuelta de mensajes.\n\nEscribime por DM y te muestro cómo quedaría con tus horarios.' + MAS_WEB,
        slides=[{'etiqueta': 'Servicio de la semana',
          'titulo': 'Turnos online. Tu agenda, sin cuaderno.',
          'acento': 'sin cuaderno',
          'dibujo': 'reloj',
          'fondo': 'oscuro'},
         {'etiqueta': 'Qué es',
          'titulo': 'Una página con tus horarios libres',
          'cuerpo': 'El cliente elige el servicio, el día y la hora. El turno queda anotado y a vos te llega '
                    'el aviso.'},
         {'etiqueta': 'Para quién',
          'titulo': 'Si trabajás con agenda',
          'items': ['Barberías y peluquerías',
                    'Estética y uñas',
                    'Talleres mecánicos',
                    'Consultorios y clases']},
         {'etiqueta': 'Qué cambia',
          'titulo': 'El cliente ve los horarios libres',
          'cuerpo': 'Puede elegir un horario mientras vos estás atendiendo.'},
         {'etiqueta': 'Cómo se usa',
          'titulo': 'Un link en tu bio y en WhatsApp',
          'cuerpo': 'No hace falta que el cliente baje una app ni cree una cuenta.'},
         {'etiqueta': 'Lo que necesito de vos',
          'titulo': 'Tus servicios, tus horarios y cuánto dura cada uno',
          'cuerpo': 'Con eso lo armo y te lo muestro funcionando antes de que decidas nada.'},
         {'etiqueta': 'Para guardar',
          'titulo': '¿Tu negocio trabaja con turnos?',
          'cuerpo': 'Guardalo para cuando lo pienses, o mandáselo a quien le sirva.',
          'fondo': 'oscuro',
          'lockup': True,
          'remate': 'galno.com.ar →'}],
    ),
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
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
