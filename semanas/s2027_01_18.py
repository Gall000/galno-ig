"""Semana del 18/01/2027. Ejecutar con python -m semanas.s2027_01_18."""

from .comun import MAS_WEB, fh, generar


CARRUSELES = {
}

PLACAS = {
    "2027-01-22-vie-retiro-instrucciones": dict(
        fecha_hora=fh("2027-01-22", 12, 30),
        hashtags=['pedidos', 'negocioslocales'],
        texto=('Si preparás pedidos para retirar, avisá cuándo pasar y qué dato usar para encontrar el pedido. '
         'Mandá ambas cosas en el mismo mensaje.'),
        datos={'etiqueta': 'Consejo',
         'titulo': 'Dejá claras las instrucciones de retiro',
         'acento': 'retiro',
         'dibujo': 'pan',
         'bajada': 'Confirmá cuándo está listo y qué tiene que mostrar el cliente.',
         'fondo': 'claro'},
    ),
}

REELS = {
    "2027-01-23-sab-negocio-en-google": dict(
        fecha_hora=fh("2027-01-23", 12, 30),
        ejemplo=True,
        hashtags=['paginaweb', 'negocioslocales'],
        ficha={'plantilla': 'reel-web',
         'duracion_s': 28,
         'datos': {'etiqueta': 'Web',
                   'titulo': '¿Tu negocio aparece en Google?',
                   'acento': 'Google',
                   'fondo': 'claro',
                   'negocio': 'Taller La Esquina',
                   'dominio': 'tallerlaesquina.example',
                   'actividad': 'Mecánica general, frenos y cambio de aceite.',
                   'horario': 'Lun a vie · 8 a 18',
                   'direccion': 'Av. del Parque 123',
                   'dibujo_web': 'llave',
                   'ejemplo': True}},
        guion=('# ¿Tu negocio aparece en Google?\n'
         '\n'
         '¿Tu negocio aparece en Google? Hacé la prueba: buscá tu nombre.\n'
         'Si no sale nada, o sale un perfil con el horario viejo, estás perdiendo gente que te está '
         'buscando.\n'
         'Una página simple alcanza: qué hacés, tus horarios, dónde estás y un botón de WhatsApp.\n'
         'Que el cliente la abra desde el celular y en diez segundos sepa todo.\n'
         'Si querés la tuya, escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Buscá el nombre de tu negocio y fijate qué información encuentra alguien desde el celular. '
         'Esta página de ejemplo muestra la actividad, los horarios, la dirección y el botón de '
         'WhatsApp.') + MAS_WEB,
    ),
    "2027-01-20-mie-desdechile-por-encargo": dict(
        fecha_hora=fh("2027-01-20", 20, 0),
        ejemplo=False,
        hashtags=['emprendedores', 'whatsappbusiness'],
        ficha={'plantilla': 'reel-agente',
         'duracion_s': 33,
         'datos': {'etiqueta': 'Agente de WhatsApp',
                   'titulo': 'DesdeChile, por encargo',
                   'acento': 'por encargo',
                   'fondo': 'oscuro',
                   'negocio': 'DesdeChile.ar',
                   'mensajes': [{'de': 'cliente',
                                 'texto': '¿Me podés traer esto? tienda.example/producto',
                                 'clave': 'me podés traer'},
                                {'de': 'agente',
                                 'texto': 'Sí. Total con envío: $ 85.000 (precio de ejemplo). ¿Querés '
                                          'encargarlo?',
                                 'clave': 'precio final'},
                                {'de': 'cliente',
                                 'texto': 'Sí, encargame uno.',
                                 'clave': 'toma el pedido'},
                                {'de': 'agente',
                                 'texto': 'Tomé tu pedido. Lucas te confirma por acá.',
                                 'clave': 'confirmo'}],
                   'aviso': '1 unidad por encargo · $ 85.000 con envío (precio de ejemplo) · '
                            'pendiente de confirmación.'}},
        guion=('# DesdeChile, pedidos por encargo (el caso real)\n'
         '\n'
         'Tuve un emprendimiento: DesdeChile punto ar. Traíamos ropa y tecnología de Chile, por '
         'encargo.\n'
         'Cada consulta era igual: «¿Me podés traer esto?», «¿Cuánto sale?».\n'
         'Y yo calculando precio, envío y cambio, uno por uno, a mano.\n'
         'Hoy lo resolvería con un agente de WhatsApp: el cliente manda el link del producto, y el '
         'agente le pasa el precio final y le toma el pedido.\n'
         'Yo sólo confirmo.\n'
         'Eso armo ahora para otros negocios. Escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Con DesdeChile.ar traía ropa y tecnología por encargo. Así tomaría hoy una consulta por '
         'WhatsApp. El precio que aparece es inventado para el ejemplo.') + MAS_WEB,
    ),
    "2027-01-18-lun-catalogo-con-stock": dict(
        fecha_hora=fh("2027-01-18", 20, 0),
        ejemplo=True,
        hashtags=['catalogoonline', 'tiendaderopa'],
        ficha={'plantilla': 'reel-demo',
         'duracion_s': 27,
         'datos': {'etiqueta': 'Demo',
                   'titulo': '¿Te preguntan si hay stock?',
                   'acento': 'hay stock',
                   'fondo': 'claro',
                   'negocio': 'Tienda Trama',
                   'enlace': 'Ver catálogo',
                   'items': [{'nombre': 'Remera lisa',
                              'precio': '$ 18.000',
                              'dibujo': 'etiqueta',
                              'detalle': 'En stock · M y L · negra',
                              'variante': 'M, negra'},
                             {'nombre': 'Buzo liviano',
                              'precio': '$ 32.000',
                              'dibujo': 'etiqueta',
                              'detalle': 'En stock · L · gris',
                              'variante': 'L, gris'}],
                   'ejemplo': True}},
        guion=('# Vendés por Instagram: catálogo con stock\n'
         '\n'
         '¿Vendés por Instagram y te preguntan todo el día si hay stock? Mirá.\n'
         'El cliente entra al catálogo y ve qué hay, en qué talles o colores, y cuánto sale.\n'
         'Elige y toca «Pedir por WhatsApp».\n'
         'Te llega el pedido completo: producto, talle y cantidad. Vos sólo confirmás.\n'
         'Si vendés productos, escribime por DM o entrá a galno punto com punto ar.\n'),
        texto=('Mostrá qué talles y colores quedan y recibí el pedido completo por WhatsApp. Las prendas y '
         'los precios del reel son de ejemplo.') + MAS_WEB,
    ),
}


def main() -> None:
    generar(CARRUSELES, PLACAS, REELS)


if __name__ == "__main__":
    main()
