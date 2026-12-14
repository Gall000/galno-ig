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
    "2026-12-23-mie-horario-google": dict(
        fecha_hora=fh("2026-12-23", 20, 0),
        hashtags=['perfildeempresa', 'negocioslocales'],
        texto=('Buscá tu local en Google y fijate qué horario ve alguien que quiere pasar. Si abrís menos horas o '
         'cerrás, revisá la fecha puntual en tu perfil.'),
        datos={'etiqueta': 'Error común',
         'titulo': 'Tu horario de siempre quedó en Google',
         'acento': 'Google',
         'dibujo': 'cartel',
         'bajada': 'Si cambiás por las fiestas, cargá el horario especial antes de cerrar.',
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
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
