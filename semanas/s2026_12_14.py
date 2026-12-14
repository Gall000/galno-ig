"""Semana del 14/12/2026. Ejecutar con python -m semanas.s2026_12_14."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2026-12-18-vie-horarios-fiestas": dict(
        fecha_hora=fh("2026-12-18", 12, 30),
        hashtags=['horarios', 'negocioslocales'],
        texto=('Si abrís menos horas por las fiestas, avisalo también donde te buscan y donde te escriben. Guardá '
         'este checklist.'),
        slides=[{'etiqueta': 'Checklist',
          'titulo': '¿Cambiás el horario por las fiestas?',
          'acento': 'horario',
          'dibujo': 'reloj',
          'fondo': 'oscuro'},
         {'titulo': 'Anotá qué días cambian',
          'cuerpo': 'Separá los días que cerrás de los que abrís menos horas. Poné la fecha completa.'},
         {'titulo': 'Actualizá Google, Instagram y WhatsApp',
          'cuerpo': 'Cargá el horario especial en Google, fijá el aviso en Instagram y repetilo en tu '
                    'mensaje de ausencia.'},
         {'titulo': 'Revisalo desde otro celular',
          'cuerpo': 'Buscá tu local y abrí el chat. ¿Se entiende cuándo volvés a atender?'}],
        ejemplo=False,
    ),
    "2026-12-19-sab-senales-whatsapp": dict(
        fecha_hora=fh("2026-12-19", 11, 0),
        hashtags=['negocioslocales', 'whatsappbusiness', 'emprendedores'],
        texto='¿Te preguntan siempre lo mismo, te mandan pedidos por audio o quedan chats pendientes mientras atendés? Revisá qué información podés dejar a mano y qué datos necesitás para confirmar cada pedido.' + MAS_WEB,
        slides=[{'etiqueta': 'Carrusel · Consejo',
          'titulo': '3 señales de que perdés pedidos por WhatsApp',
          'acento': 'perdés pedidos',
          'dibujo': 'servilleta',
          'fondo': 'claro'},
         {'etiqueta': 'Señal 1',
          'titulo': 'Respondés lo mismo diez veces por día',
          'cuerpo': 'Precio, horario, si hay stock. Cada pregunta repetida es un cliente esperando una '
                    'respuesta que podría leer solo.'},
         {'etiqueta': 'Señal 2',
          'titulo': 'Los pedidos llegan en audios',
          'cuerpo': 'Si un dato queda poco claro, tenés que volver a preguntar. Confirmá por escrito el '
                    'producto y la cantidad.'},
         {'etiqueta': 'Señal 3',
          'titulo': 'Contestás tarde porque estás atendiendo',
          'cuerpo': 'Si estás atendiendo, dejá un mensaje con el horario en el que retomás los chats.'},
         {'etiqueta': 'Qué hacer',
          'titulo': 'Que el cliente se responda solo',
          'items': ['Lista con precios al día',
                    'Instrucciones para mandar el pedido por escrito',
                    'Horarios y opciones de entrega a la vista']},
         {'etiqueta': 'El resultado',
          'titulo': 'Menos mensajes, pedidos más claros',
          'cuerpo': 'Con el pedido por escrito, podés revisar los datos antes de confirmar y preparar.'},
         {'etiqueta': 'Para guardar',
          'titulo': 'Revisá estas 3 señales esta semana',
          'cuerpo': 'Si te sirvió, guardalo o mandáselo a alguien que tenga un local.',
          'fondo': 'oscuro',
          'lockup': True,
          'remate': 'galno.com.ar →'}],
    ),
}

PLACAS = {
}

REELS = {
    "2026-12-16-mie-demo-pedidos": dict(
        fecha_hora=fh("2026-12-16", 20, 0),
        ejemplo=True,
        hashtags=['pizzeria', 'pedidosonline', 'gastronomia'],
        ficha={'plantilla': 'reel-demo',
         'duracion_s': 26,
         'datos': {'etiqueta': 'Reel · Demo',
                   'titulo': '¿Seguís tomando pedidos por audio?',
                   'acento': 'por audio',
                   'fondo': 'claro',
                   'negocio': 'Pizzería Ejemplo',
                   'items': [{'nombre': 'Muzzarella', 'precio': '$ 9.500'},
                             {'nombre': 'Napolitana', 'precio': '$ 11.000'},
                             {'nombre': 'Fugazzeta', 'precio': '$ 10.800'},
                             {'nombre': 'Empanadas x6', 'precio': '$ 8.400'}],
                   'cierre_titulo': 'Pedidos claros, sin audios.',
                   'cierre_bajada': 'Escribime por DM o entrá a galno.com.ar',
                   'subtitulos': [{'desde_ms': 0,
                                   'hasta_ms': 3500,
                                   'texto': 'Así pide un cliente sin mandarte un audio'},
                                  {'desde_ms': 3500,
                                   'hasta_ms': 9500,
                                   'texto': 'Ve la carta con precios actualizados'},
                                  {'desde_ms': 9500, 'hasta_ms': 16500, 'texto': 'Arma el pedido tocando +'},
                                  {'desde_ms': 16500,
                                   'hasta_ms': 23500,
                                   'texto': 'Y te llega completo por WhatsApp'}],
                   'ejemplo': True}},
        guion=(
            '# Guion · 2026-11-17-mar-demo-pedidos\n'
            '\n'
            '[0-3 s] ¿Seguís tomando pedidos por audio? Mirá cómo pide un cliente en esta pizzería, que es un ejemplo.\n'
            '[3-9 s] Entra al link, ve la carta con los precios de hoy.\n'
            '[9-16 s] Toca más en lo que quiere: una muzza, una napo, una docena de empanadas.\n'
            '[16-23 s] Y toca «Pedir por WhatsApp». A vos te llega el pedido completo, escrito, listo para preparar.\n'
            '[23-26 s] Si tu local toma pedidos, escribime por DM o entrá a galno punto com punto ar.\n'
        ),
        texto='Negocio de ejemplo: así pide un cliente en una pizzería sin mandar un audio.\n\nVe la carta con precios, arma el pedido y te llega por WhatsApp completo y por escrito. Vos lo preparás, sin anotar nada.\n\nSirve para pizzerías, rotiserías, heladerías y cualquier local que tome pedidos. Escribime por DM.' + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
