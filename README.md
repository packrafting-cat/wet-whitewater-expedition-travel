# WET · Whitewater Expedition Travel

Web de expediciones de kayak en aguas bravas. La primera expedición que presentamos es **Mama Ganga River Trip**, en el Himalaya indio. La web está en castellano, inglés, italiano y francés. Incluye la expedición, el equipo, colaboradores, galería, crónicas y contacto por WhatsApp.

## 1. Chris, revisa la primera versión

- **Expedición a la India.** Confirma el itinerario de la próxima edición, las fechas, el precio, qué incluye el viaje y el nivel requerido. La web distingue el programa del dossier original de la crónica de 2026.
- **Equipo.** Revisa tu presentación y envíanos el texto y la foto definitivos de Matilde. Su ficha contiene texto e imagen provisionales.
- **Fotos y colaboradores.** Confirma las imágenes que podemos publicar y cómo presentar a los colaboradores. Si alguna foto necesita crédito, indícanos el nombre que debemos mostrar.
- **Contacto.** Comprueba desde el móvil que el botón de WhatsApp abre una conversación contigo. Decide si quieres añadir también un correo de WET.

### Dossier de Mama Ganga River Trip

Cada versión de la web enlaza a su PDF desde la sección **India**. Los PDF se sirven desde la propia web.

[Castellano](dossiers/mama-ganga-river-trip-es.pdf) · [English](dossiers/mama-ganga-river-trip-en.pdf) · [Italiano](dossiers/mama-ganga-river-trip-it.pdf) · [Français](dossiers/mama-ganga-river-trip-fr.pdf)

## 2. Publica la web en Cloudflare Pages

En GitHub, la rama de producción es `main`. Si el proyecto ya existe en Cloudflare Pages, abre ese proyecto y revisa sus ajustes. Para darlo de alta por primera vez:

1. En el [panel de Cloudflare](https://dash.cloudflare.com/), abre **Workers & Pages → Create application → Pages → Import an existing Git repository**.
2. Conecta GitHub, autoriza el repositorio `packrafting-cat/wet-whitewater-expedition-travel` y selecciónalo.
3. Pulsa **Begin setup** y usa esta configuración:

   | Campo | Valor |
   | --- | --- |
   | Project name | `wet-whitewater-expedition-travel`, si está disponible |
   | Production branch | `main` |
   | Framework preset | `None` |
   | Root directory | Vacío |
   | Build output directory | `dist` |

   Pega este comando en **Build command**:

   ```sh
   mkdir -p dist && cp -R index.html colaboradores.html assets dossiers en it fr dist/
   ```

4. Pulsa **Save and Deploy**. Abre la dirección `*.pages.dev` que indique Cloudflare. Prueba los cuatro idiomas, sus PDF y WhatsApp.
5. Los cambios que entren en `main` activarán un nuevo despliegue. Los cambios en otras ramas se pueden revisar mediante las previsualizaciones de Cloudflare Pages.

[Guía de Cloudflare Pages con GitHub](https://developers.cloudflare.com/pages/get-started/git-integration/)

## 3. Decide el dominio y el correo

Puedes empezar con la dirección `*.pages.dev` del plan gratuito. Si más adelante eliges un dominio propio, regístralo a tu nombre o al del proyecto, revisa el coste de renovación y conéctalo desde **Custom domains**. El dominio y un buzón con correo propio se contratan por separado. [Guía de dominios en Cloudflare Pages](https://developers.cloudflare.com/pages/configuration/custom-domains/)

## 4. Comparte el enlace

Añade la dirección de la web a la bio de [@chriscux](https://www.instagram.com/chriscux/) o al perfil que decidas dedicar a WET. Puedes presentar primero el proyecto y luego compartir el dossier y una crónica de India. Si Govin Kayak o Packrafting.cat presentan una salida, pueden enlazar a la página de la expedición.

## 5. Mantén al día la web

Cuando se confirme una salida, revisa a la vez las fechas, el precio y el itinerario en la web y los dosieres. Para pedir una actualización, envía el texto definitivo, las fotos con sus créditos y la fecha a partir de la cual puede publicarse.

- **Textos y traducciones:** `content.py`.
- **Estructura HTML:** `build.py`.
- **Estilos, fotos y logo:** `assets/`.
- **PDF enlazados en la web:** `dossiers/`.
- **Páginas generadas:** inglés en la raíz, castellano en `en/es/`, italiano en `it/` y francés en `fr/`. La galería tiene su propia página en cada idioma.

Para actualizar las páginas y revisarlas en el ordenador desde la raíz del repositorio (Python 3.10+):

```sh
python3 build.py
python3 -m http.server 8000
```

Abre [la vista local](http://localhost:8000/) e incluye las páginas HTML regeneradas en el mismo cambio de GitHub. La fotografía provisional de la ficha de Matilde procede de [Pexels](https://www.pexels.com/photo/1365425/).

## In breve, per Chris

1. Conferma itinerario, date, prezzo, livello richiesto e servizi inclusi per la prossima spedizione in India.
2. Rivedi il tuo profilo e mandaci il testo e la foto definitivi per la scheda di Matilde. Conferma anche le foto, i crediti e i collaboratori.
3. Prova il contatto WhatsApp dal telefono. Dopo la pubblicazione, controlla il sito e il dossier in tutte e quattro le lingue.
4. Condividi il link sul profilo Instagram e con i collaboratori. Quando confermi una nuova partenza, comunicaci i dati da aggiornare sul sito e nei PDF.

## Configurar los canales de contacto

En `contact.py`, añade la dirección pública confirmada de Chris en `EMAIL` y los enlaces oficiales en `INSTAGRAM` y `YOUTUBE`. Sustituye la dirección ficticia del pie por la confirmada, o elimina ese bloque si WET no publica un domicilio de contacto.

Para activar el formulario, confirma el buzón receptor con Chris y configura una clave pública de [Web3Forms](https://docs.web3forms.com/getting-started/installation) para ese buzón. Completa y valida los textos legales en `LEGAL_COPY` antes de poner la clave pública en `WEB3FORMS_KEY`. Regenera las páginas con `python3 build.py`, sube el cambio y verifica con una consulta de prueba que Chris la recibe y puede responder al remitente.
