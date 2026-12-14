"""Semana del 28/12/2026. Ejecutar con python -m semanas.s2026_12_28."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2026-12-28-lun-mensaje-vacaciones": dict(
        fecha_hora=fh("2026-12-28", 8, 30),
        hashtags=['whatsappbusiness', 'negocioslocales'],
        texto=('Mensaje de ausencia para un negocio de ejemplo. Adaptá la fecha, programá cuándo se activa y '
         'probalo desde otro chat.'),
        slides=[{'etiqueta': 'Checklist',
          'titulo': 'Dejá listo tu mensaje de vacaciones',
          'acento': 'vacaciones',
          'dibujo': 'reloj',
          'fondo': 'oscuro'},
         {'titulo': 'Poné la fecha de regreso',
          'cuerpo': 'Incluí el día desde el que volvés a responder. Si retomás en un horario específico, '
                    'agregalo.'},
         {'titulo': 'Dejá una instrucción',
          'cuerpo': 'Si se pueden dejar consultas, pedí solo lo que necesitás para responder cuando '
                    'vuelvas.'},
         {'titulo': 'Mensaje de ejemplo',
          'cuerpo': '«Estamos de vacaciones. Volvemos a responder el martes 12/01. Dejanos tu consulta y la '
                    'leemos a partir de ese día».'}],
        ejemplo=True,
    ),
    "2027-01-02-sab-enero-pendientes": dict(
        fecha_hora=fh("2027-01-02", 11, 0),
        hashtags=['whatsappbusiness', 'negocioslocales'],
        texto=('Si tenés un rato tranquilo en enero, ordená los chats por lo que falta hacer. Así sabés por dónde '
         'retomar.'),
        slides=[{'etiqueta': 'Checklist',
          'titulo': 'Ordená los chats pendientes de enero',
          'acento': 'pendientes',
          'dibujo': 'servilleta',
          'fondo': 'oscuro'},
         {'titulo': 'Empezá por lo acordado',
          'cuerpo': 'Buscá los pedidos y turnos que ya confirmaste. Anotá la próxima acción para cada uno.'},
         {'titulo': 'Agrupá las consultas abiertas',
          'cuerpo': 'Juntá los chats que esperan horario, disponibilidad o respuesta. Arrancá por los que '
                    'tienen fecha.'},
         {'titulo': 'Cerrá cada conversación',
          'cuerpo': 'Respondé con lo que se acordó o con el dato que falta. Marcá el chat como resuelto '
                    'recién ahí.'}],
        ejemplo=False,
    ),
}

PLACAS = {
    "2026-12-30-mie-aviso-cierre": dict(
        fecha_hora=fh("2026-12-30", 20, 0),
        hashtags=['instagramparanegocios', 'negocioslocales'],
        texto=('Si cerrás por vacaciones, fijá el aviso en Instagram. El día que vuelvas, desanclalo y revisá que '
         'el horario habitual vuelva a quedar a mano.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Fijá el aviso de cierre',
         'acento': 'Fijá',
         'dibujo': 'cartel',
         'bajada': 'Dejá la fecha de vuelta visible en tu perfil.',
         'fondo': 'claro'},
    ),
}

REELS = {
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
