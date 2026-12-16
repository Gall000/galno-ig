"""Semana del 21/12/2026. Ejecutar con python -m semanas.s2026_12_21."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2026-12-22-mar-pedidos-para-retirar": dict(
        fecha_hora=fh("2026-12-22", 12, 30),
        hashtags=['pedidos', 'negocioslocales'],
        texto=('Negocio de ejemplo: una pizzería que toma pedidos para retirar. Mandá el resumen en un mensaje y '
         'pedí que te confirmen si está todo bien.'),
        slides=[{'etiqueta': 'Antes y después',
          'titulo': 'Dejá listo el pedido para retirar',
          'acento': 'retirar',
          'dibujo': 'pizza',
          'fondo': 'claro'},
         {'titulo': 'Antes · chat de ejemplo',
          'cuerpo': '«Paso a buscarlo más tarde». Queda pendiente acordar qué se lleva y a qué hora.'},
         {'titulo': 'Después · confirmación de ejemplo',
          'cuerpo': '«Te guardo dos pizzas de muzzarella. Retiro acordado a las 20:30».'},
         {'titulo': 'Revisá antes de mandar',
          'cuerpo': 'Repetí producto, cantidad y horario. Si hay un cambio, confirmalo en el mismo chat.'}],
        ejemplo=True,
    ),
}

PLACAS = {
    "2026-12-21-lun-ultimo-pedido-fiestas": dict(
        fecha_hora=fh("2026-12-21", 8, 30),
        hashtags=['gastronomia', 'negocioslocales'],
        texto=('Si hacés panes o budines para las fiestas, publicá cuándo cerrás los pedidos y cuándo se retiran. '
         'Cuando completes los cupos, actualizá el aviso.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Avisá hasta cuándo tomás pedidos',
         'acento': 'hasta cuándo',
         'dibujo': 'pan',
         'bajada': 'Poné la fecha límite y el horario de retiro en el mismo aviso.',
         'fondo': 'oscuro'},
    ),
    "2026-12-26-sab-confirmacion-pedidos": dict(
        fecha_hora=fh("2026-12-26", 11, 0),
        hashtags=['whatsappbusiness', 'negocioslocales'],
        texto=('El visto solo te dice que se abrió el chat. Si el pedido sigue en pie, respondé con el resumen y '
         'el horario acordado.'),
        datos={'etiqueta': 'Mito y realidad',
         'titulo': 'Un pedido leído no está confirmado',
         'acento': 'confirmado',
         'dibujo': 'servilleta',
         'bajada': 'Acordá por chat qué preparás y cuándo se entrega.',
         'fondo': 'claro'},
    ),
}

REELS = {
    "2026-12-23-mie-agente-de-noche": dict(
        fecha_hora=fh("2026-12-23", 20, 0),
        ejemplo=True,
        hashtags=['whatsappbusiness', 'negocioslocales'],
        ficha={'plantilla': 'reel-agente',
         'duracion_s': 29,
         'datos': {'etiqueta': 'Agente de WhatsApp',
                   'titulo': '¿Quién contesta a las once?',
                   'acento': 'a las once',
                   'fondo': 'claro',
                   'negocio': 'Tienda Nube de Papel',
                   'mensajes': [{'de': 'cliente', 'texto': '¿Hacen envíos?', 'clave': 'hacen envíos'},
                                {'de': 'agente',
                                 'texto': 'Sí. Enviamos de lunes a viernes. ¿A qué localidad?',
                                 'clave': 'envíos'},
                                {'de': 'cliente',
                                 'texto': 'A Rosario. ¿Puedo programar la entrega para un evento?',
                                 'clave': 'consulta'},
                                {'de': 'agente',
                                 'texto': 'Le dejo tu consulta al equipo para que confirme la fecha.',
                                 'clave': 'te avisa'}],
                   'aviso': 'Envío a Rosario · confirmar fecha de entrega.',
                   'ejemplo': True}},
        guion=('# Agente de WhatsApp de noche\n'
         '\n'
         'Son las once de la noche y te escriben: «¿Hacen envíos?». Vos estás durmiendo.\n'
         'A la mañana contestás… y ya compró en otro lado.\n'
         'Mirá esto: un agente que contesta el WhatsApp de tu negocio.\n'
         'Responde precios, horarios y envíos, con lo que vos le cargaste. Y si la consulta es rara, '
         'te avisa a vos.\n'
         'Vos dormís, y el negocio sigue atendiendo.\n'
         'Si te pasa esto, escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Si te preguntan por un envío a las once de la noche, tu negocio puede responder con los '
         'datos que ya cargaste. Mirá cómo funciona en una tienda de ejemplo.') + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
