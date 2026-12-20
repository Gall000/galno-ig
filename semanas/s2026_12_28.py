"""Semana del 28/12/2026. Ejecutar con python -m semanas.s2026_12_28."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2026-12-28-lun-mensaje-vacaciones": dict(
        fecha_hora=fh("2026-12-28", 8, 30),
        hashtags=['whatsappbusiness', 'negocioslocales'],
        texto=('Mensaje de ausencia para cuando tu negocio cierra por vacaciones. Adaptá la fecha, programá cuándo se activa y '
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
}

REELS = {
    "2026-12-30-mie-checklist-vacaciones": dict(
        fecha_hora=fh("2026-12-30", 20, 0),
        ejemplo=False,
        hashtags=['whatsappbusiness', 'negocioslocales'],
        ficha={'plantilla': 'reel-lista',
         'duracion_s': 28,
         'datos': {'etiqueta': 'Checklist',
                   'titulo': 'Antes de irte de vacaciones',
                   'acento': 'vacaciones',
                   'fondo': 'oscuro',
                   'consejos': [{'titulo': 'Dejá un mensaje automático',
                                 'detalle': 'Decí en WhatsApp cuándo volvés.',
                                 'dibujo': 'servilleta'},
                                {'titulo': 'Subí una historia destacada',
                                 'detalle': 'Dejá visible la fecha de vuelta.',
                                 'dibujo': 'cartel'},
                                {'titulo': 'Actualizá tu horario',
                                 'detalle': 'Marcá en Google los días que cerrás.',
                                 'dibujo': 'reloj'}]}},
        guion=('# Antes de irte de vacaciones (sale fin de diciembre)\n'
         '\n'
         '¿Te vas de vacaciones en enero? Antes de cerrar, hacé tres cosas.\n'
         'Uno: dejá un mensaje automático en WhatsApp que diga cuándo volvés.\n'
         'Dos: subí una historia destacada con la fecha de vuelta.\n'
         'Tres: cambiá el horario en Google.\n'
         'Diez minutos, y no perdés clientes mientras no estás.\n'
         'Si querés una mano, escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Antes de cerrar por vacaciones, dejá la fecha de vuelta en WhatsApp y en una historia '
         'destacada. Actualizá también el horario que aparece en Google.') + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
