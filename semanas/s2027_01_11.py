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
    "2027-01-13-mie-agente-whatsapp": dict(
        fecha_hora=fh("2027-01-13", 20, 0),
        hashtags=['whatsappbusiness', 'negocioslocales'],
        texto='El agente de WhatsApp de Galno responde las consultas habituales por tu negocio y te avisa cuando hace falta que intervengas. Escribime por DM para ver cómo quedaría.' + MAS_WEB,
        slides=[{'etiqueta': 'Servicio de Galno',
          'titulo': 'WhatsApp responde mientras atendés',
          'acento': 'mientras atendés',
          'dibujo': 'llave',
          'fondo': 'oscuro'},
         {'titulo': 'Respondé lo repetido',
          'cuerpo': 'El agente de WhatsApp contesta por tu negocio con los horarios, servicios e '
                    'indicaciones que le das.'},
         {'titulo': 'Recibí un aviso',
          'cuerpo': 'Si una consulta necesita tu intervención, el agente te avisa para que puedas '
                    'retomarla.'},
         {'titulo': 'Elegí qué deriva',
          'cuerpo': 'Definí qué puede contestar y qué preferís resolver vos, como un presupuesto que '
                    'requiere revisar el trabajo.'}],
        ejemplo=False,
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
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
