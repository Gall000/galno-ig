"""Semana del 11/01/2027. Ejecutar con python -m semanas.s2027_01_11."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
    "2027-01-11-lun-errores-carta": dict(
        fecha_hora=fh("2027-01-11", 8, 30),
        hashtags=['gastronomia', 'cartadigital', 'negocioslocales'],
        texto='Abrí tu carta desde el celular y probá encontrar un plato. ¿Se lee bien? ¿El precio está al día? ¿Queda claro cómo pedir? Guardá el carrusel para revisarla cuando tengas un rato.' + MAS_WEB,
        slides=[{'etiqueta': 'Carrusel · Gastronomía',
          'titulo': '5 errores de la carta digital de tu local',
          'acento': '5 errores',
          'dibujo': 'taza',
          'fondo': 'claro'},
         {'etiqueta': 'Error 1',
          'titulo': 'Es una foto o un PDF',
          'cuerpo': 'En el celular hay que hacer zoom para leer. Nadie hace zoom con hambre.'},
         {'etiqueta': 'Error 2',
          'titulo': 'Precios viejos',
          'cuerpo': 'Revisá que los precios de la carta coincidan con los que usás al cobrar.'},
         {'etiqueta': 'Error 3',
          'titulo': 'No dice cómo pedir',
          'cuerpo': 'Dejá a mano un botón para pedir o explicá cómo se hace el pedido.'},
         {'etiqueta': 'Error 4',
          'titulo': 'Todo en una sola lista',
          'cuerpo': 'Sin categorías, el cliente scrollea y no encuentra. Entradas, principales, bebidas, '
                    'postres: arriba y fáciles de tocar.'},
         {'etiqueta': 'Error 5',
          'titulo': 'No está en tu bio',
          'cuerpo': 'Poné el enlace donde te buscan: la bio de Instagram, tu perfil de Google o el QR de la '
                    'mesa.'},
         {'etiqueta': 'Para guardar',
          'titulo': '¿Cuántos tiene tu carta?',
          'cuerpo': 'Si te sirvió, guardalo o mandáselo a alguien que tenga un local.',
          'fondo': 'oscuro',
          'lockup': True,
          'remate': 'galno.com.ar →'}],
    ),
    "2027-01-16-sab-consultas-instagram": dict(
        fecha_hora=fh("2027-01-16", 11, 0),
        hashtags=['instagramparanegocios', 'negocioslocales'],
        texto=('Si te escriben por Instagram, revisá solicitudes y comentarios además de los chats de siempre. '
         'Guardá esta lista para cuando actualices el perfil.'),
        slides=[{'etiqueta': 'Errores comunes',
          'titulo': '¿Dónde quedaron las consultas de Instagram?',
          'acento': 'consultas',
          'dibujo': 'servilleta',
          'fondo': 'oscuro'},
         {'titulo': 'Dejar las solicitudes sin revisar',
          'cuerpo': 'Miralas cuando empieces a responder mensajes. Puede haber consultas de gente que '
                    'todavía no seguís.'},
         {'titulo': 'Dejar preguntas abiertas en comentarios',
          'cuerpo': 'Respondé la duda general ahí. Si necesitás datos para tomar un pedido, seguí por '
                    'privado.'},
         {'titulo': 'Dar horarios distintos',
          'cuerpo': 'Revisá que el horario de la bio coincida con el que mandás por chat.'}],
        ejemplo=False,
    ),
}

PLACAS = {
    "2027-01-15-vie-datos-taller": dict(
        fecha_hora=fh("2027-01-15", 12, 30),
        hashtags=['taller', 'negocioslocales'],
        texto=('Si te consultan por una falla, pedí esos datos en el primer mensaje y aclarales cuál es el próximo '
         'paso para revisar el vehículo.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Pedí los datos justos para el taller',
         'acento': 'datos justos',
         'dibujo': 'llave',
         'bajada': 'Modelo, año y qué problema está notando la persona.',
         'fondo': 'claro'},
    ),
}

REELS = {
    "2027-01-13-mie-agente-taller": dict(
        fecha_hora=fh("2027-01-13", 20, 0),
        ejemplo=True,
        hashtags=['tallermecanico', 'whatsappbusiness'],
        ficha={'plantilla': 'reel-agente',
         'duracion_s': 29,
         'datos': {'etiqueta': 'Agente de WhatsApp',
                   'titulo': 'El WhatsApp del taller',
                   'acento': 'taller',
                   'fondo': 'oscuro',
                   'negocio': 'Taller La Esquina',
                   'mensajes': [{'de': 'cliente',
                                 'texto': '¿Cuánto sale un cambio de aceite? ¿Tenés lugar el jueves?',
                                 'clave': 'cuánto sale'},
                                {'de': 'agente',
                                 'texto': '¿Qué auto tenés y qué necesitás revisar?',
                                 'clave': 'qué auto'},
                                {'de': 'cliente',
                                 'texto': 'Un Gol 2018. Quiero hacerle el cambio de aceite.',
                                 'clave': 'qué le pasa'},
                                {'de': 'agente',
                                 'texto': 'Hay lugar el jueves a las 10. Le paso la consulta al '
                                          'taller.',
                                 'clave': 'qué día'}],
                   'aviso': 'Gol 2018 · cambio de aceite · jueves a las 10.',
                   'ejemplo': True}},
        guion=('# Taller mecánico\n'
         '\n'
         'Estás abajo de un auto y suena el celular.\n'
         '«¿Cuánto sale un cambio de aceite?» «¿Tenés lugar el jueves?»\n'
         'Y vos, con las manos llenas de grasa, no podés contestar.\n'
         'Un agente de WhatsApp le pregunta qué auto tiene y qué le pasa, le dice qué día hay lugar, '
         'y te deja todo anotado.\n'
         'Vos seguís trabajando tranquilo.\n'
         'Si tenés taller, escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Mientras estás con un auto, alguien pregunta si hay lugar el jueves. En este taller de '
         'ejemplo, el agente pide los datos y te deja la consulta anotada.') + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
