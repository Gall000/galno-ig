"""Semana del 04/01/2027. Ejecutar con python -m semanas.s2027_01_04."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2027-01-08-vie-reprogramar-turnos": dict(
        fecha_hora=fh("2027-01-08", 12, 30),
        hashtags=['turnos', 'negocioslocales'],
        texto=('Cuando alguien cambia un turno, dejá el acuerdo por escrito y actualizá la agenda en el mismo '
         'momento.'),
        slides=[{'etiqueta': 'Checklist',
          'titulo': '¿Te piden cambiar un turno?',
          'acento': 'cambiar',
          'dibujo': 'reloj',
          'fondo': 'claro'},
         {'titulo': 'Ubicá el turno original',
          'cuerpo': 'Pedí el día y la hora reservados. En un consultorio, evitá pedir detalles médicos por '
                    'el chat.'},
         {'titulo': 'Ofrecé horarios libres',
          'cuerpo': 'Pasá opciones concretas y esperá a que la persona elija una.'},
         {'titulo': 'Confirmá el cambio',
          'cuerpo': 'Repetí la nueva fecha y hora. Liberá el turno anterior en tu agenda.'}],
        ejemplo=False,
    ),
}

PLACAS = {
    "2027-01-09-sab-link-bio": dict(
        fecha_hora=fh("2027-01-09", 11, 0),
        hashtags=['instagramparanegocios', 'negocioslocales'],
        texto=('Entrá a tu perfil, tocá el link y fijate si encontrás lo que promete. Si pide permisos o manda a '
         'una página vieja, cambialo.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Probá el link de tu bio',
         'acento': 'link',
         'dibujo': 'cartel',
         'bajada': 'Abrilo desde otro celular y hacé el mismo recorrido que un cliente.',
         'fondo': 'oscuro'},
    ),
}

REELS = {
    "2027-01-04-lun-mito-pedidos-online": dict(
        fecha_hora=fh("2027-01-04", 20, 0),
        ejemplo=True,
        hashtags=['pedidosonline', 'negocioslocales'],
        ficha={'plantilla': 'reel-demo',
         'duracion_s': 27,
         'datos': {'etiqueta': 'Demo',
                   'titulo': '¿Pedir online es complicado?',
                   'acento': 'complicado',
                   'fondo': 'claro',
                   'negocio': 'Pizzería del Barrio',
                   'items': [{'nombre': 'Muzzarella', 'precio': '$ 9.500', 'dibujo': 'pizza'},
                             {'nombre': 'Napolitana', 'precio': '$ 11.000', 'dibujo': 'pizza'}],
                   'ejemplo': True}},
        guion=('# Mito: pedidos online es caro\n'
         '\n'
         '«Tener pedidos online es caro y complicado.» Mito.\n'
         'No necesitás una aplicación ni aprender un sistema nuevo.\n'
         'Con un link y tu mismo WhatsApp alcanza: el cliente elige, te manda el pedido, y vos lo '
         'preparás.\n'
         'Lo armamos con tu carta, tus precios y tus horarios.\n'
         'Si querés verlo andando, escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Con tu carta y tu WhatsApp ya podés recibir un pedido con productos, cantidades y total. La '
         'carta y los precios del reel son de ejemplo.') + MAS_WEB,
    ),
    "2027-01-06-mie-antes-despues-turnos": dict(
        fecha_hora=fh("2027-01-06", 20, 0),
        ejemplo=True,
        hashtags=['barberia', 'turnosonline', 'emprendedores'],
        ficha={'plantilla': 'reel-antes-despues',
         'duracion_s': 26,
         'datos': {'etiqueta': 'Reel · Antes y después',
                   'titulo': 'Diez mensajes para sacar un turno',
                   'acento': 'Diez mensajes',
                   'fondo': 'oscuro',
                   'negocio': 'Barbería Ejemplo',
                   'antes': [{'texto': 'Hola! Tenés lugar el sábado?', 'yo': False},
                             {'texto': 'Hola! A qué hora te queda bien?', 'yo': True},
                             {'texto': 'A la tarde, tipo 4?', 'yo': False},
                             {'texto': 'A las 4 no, tengo 17:30', 'yo': True},
                             {'texto': 'Uh, y a la mañana?', 'yo': False}],
                   'despues_titulo': 'Sábado 21 · Corte',
                   'turnos': [{'hora': '10:00', 'estado': 'tomado'},
                              {'hora': '11:00', 'estado': 'libre'},
                              {'hora': '16:00', 'estado': 'tomado'},
                              {'hora': '17:30', 'estado': 'libre'},
                              {'hora': '18:30', 'estado': 'libre'}],
                   'elegido': 1,
                   'confirmacion': 'Turno confirmado · Sáb 11:00',
                   'cierre_titulo': 'Tu agenda se llena sola.',
                   'cierre_bajada': 'Escribime por DM o entrá a galno.com.ar',
                   'subtitulos': [{'desde_ms': 0,
                                   'hasta_ms': 10500,
                                   'texto': 'Antes: ida y vuelta mientras estás atendiendo'},
                                  {'desde_ms': 10500,
                                   'hasta_ms': 17000,
                                   'texto': 'Después: el cliente ve los horarios libres'},
                                  {'desde_ms': 17000,
                                   'hasta_ms': 23500,
                                   'texto': 'Elige uno y queda confirmado'}],
                   'ejemplo': True}},
        guion=(
            '# Guion · 2026-11-18-mie-antes-despues-turnos\n'
            '\n'
            '[0-3 s] Diez mensajes para sacar un turno. Esto pasa en una barbería de ejemplo.\n'
            '[3-10 s] «¿Tenés lugar el sábado?» «¿A qué hora?» «¿Tipo cuatro?» «No, tengo cinco y media»… y vos con la máquina en la mano.\n'
            '[10-17 s] Ahora, con turnos online: el cliente abre el link y ve qué horarios están libres.\n'
            '[17-23 s] Toca el de las once, y listo, queda confirmado. A vos te llega el aviso.\n'
            '[23-26 s] Si trabajás con turnos, escribime por DM o entrá a galno punto com punto ar.\n'
        ),
        texto='Negocio de ejemplo: una barbería antes y después de tener turnos online.\n\nAntes: diez mensajes para encontrar un horario, mientras estás cortando. Después: el cliente ve lo libre y reserva solo.\n\nEscribime por DM si querés verlo con tus horarios.' + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
