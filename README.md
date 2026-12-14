# Galno IG

Contenido y publicación del Instagram de Galno Assist.

- `plantillas/`: plantillas HTML con la marca Galno 2.0 (guía canónica en el vault, §15). Colores y tipografía en `tema.css` y `reel.css`; logos oficiales en `marca/`; dibujos en `_dibujos.html`. Campos útiles: `fondo` (claro|oscuro, alternar en la grilla), `acento` (palabra del título en lacre, una por pieza), `dibujo` (tijera, taza, pizza, llave, pan, servilleta, reloj, cartel).
- `cola/<id>/`: una carpeta por publicación con `post.yaml`, archivos (`.jpg` / `.mp4`) y, en reels, `reel.yaml` + `guion.md`.
- `galno_ig/`: render, cola, vista semanal, publicador.
- `.github/workflows/publicar.yml`: publica sola lo **aprobado**, 4 veces por día, con la API oficial de Meta.

## Uso semanal

```bash
.venv/Scripts/python -m galno_ig semana 2026-11-16      # vista para aprobar (salida/semana-....html)
.venv/Scripts/python -m galno_ig aprobar <id> <id> ...  # sólo lo aprobado se publica
.venv/Scripts/python -m galno_ig audio <id> voz.m4a     # domingo: carga la voz de un reel
.venv/Scripts/python -m galno_ig exportar 2026-11-16    # plan B: carpeta para Business Suite
```

Estados: `borrador` → `aprobado` → `publicando` → `publicado` (o `error` / `vencido`).
Una publicación rechazada queda en estado `rechazado`.
Un reel sin voz nunca sale: a su hora sale una publicación de reserva (`reserva: true`).

Acceso a Meta: ver `LEEME-meta.md`.

## Aprobar desde Notion

Creá una base de datos llamada **Publicaciones** con estas propiedades exactas.

| Propiedad | Tipo | Opciones |
| --- | --- | --- |
| Nombre | Título | |
| Fecha | Fecha | |
| Tipo | Selección | `carrusel`, `imagen`, `reel` |
| Estado | Selección | `Pendiente`, `Aprobado`, `Rechazado` |
| Texto | Texto | |
| Error | Texto | |

Creá una integración interna de Notion con permisos para leer, insertar y actualizar
contenido. En el menú de la base, agregala desde **Conexiones**. Copiá el token
de la integración y el ID de la base (el identificador de 32 caracteres de su URL,
antes de `?`).

Guardá `NOTION_TOKEN` y `NOTION_PUBLICACIONES_DB` en el entorno o en el
`.env` local. Configurá ahí también `BASE_URL` con la misma URL de GitHub
Pages que usa el publicador. En GitHub, agregá las dos credenciales de Notion como
secretos del repositorio en **Settings → Secrets and variables → Actions**.

```bash
.venv/Scripts/python -m galno_ig notion subir 2026-11-16
.venv/Scripts/python -m galno_ig notion traer
```

`subir` carga los borradores de la semana y las reservas pendientes. Las
imágenes se ven cuando los archivos de la cola están disponibles en GitHub Pages.
Guardá los `notion_id` de los `post.yaml` en el repositorio para que Actions
pueda vincular cada decisión con su publicación.

En el celular, revisá las páginas y cambiá **Estado** a **Aprobado** o
**Rechazado**. Actions trae las decisiones antes de publicar. También podés
ejecutar `traer` localmente. Si aparece un problema de validación en **Error**,
corregí el post y volvé a sincronizar. Si aparece **Falta voz**, ejecutá
`traer` en un entorno preparado para renderizar y con las credenciales de
ElevenLabs, o cargá la voz con `audio`. Guardá los cambios de la cola para
que el publicador reciba el reel listo.

## Voz con ElevenLabs

Configurá `ELEVENLABS_API_KEY` y `ELEVENLABS_VOICE_ID` en el entorno o en el
`.env` local de la raíz, con una línea `NOMBRE=valor` por variable. Mantené la
clave fuera del repositorio.

```bash
.venv/Scripts/python -m galno_ig voz <id> [<id> ...]
```

El comando genera `voz.mp3` con la voz clonada de Lucas y vuelve a renderizar
cada reel. Si el guion tiene una nota «ANTES DE APROBAR», usá `--igual` para
generar la voz de todos modos.
