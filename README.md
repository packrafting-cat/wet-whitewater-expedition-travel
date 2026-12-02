# WET · Whitewater Expedition Travel

Web de expediciones de kayak en aguas bravas. La primera expedición que presentamos es **Mama Ganga River Trip**, en el Himalaya indio. La web está en castellano, inglés, italiano y francés. Incluye la expedición, el equipo, colaboradores, galería, crónicas y contacto por WhatsApp.

### Dossier de Mama Ganga River Trip

Cada versión de la web enlaza a su PDF desde la sección **India**. Los PDF se sirven desde la propia web. Són borradores de lo que habría hay que repasarlos...

[Castellano](dossiers/mama-ganga-river-trip-es.pdf) · [English](dossiers/mama-ganga-river-trip-en.pdf) · [Italiano](dossiers/mama-ganga-river-trip-it.pdf) · [Français](dossiers/mama-ganga-river-trip-fr.pdf)

## 2. La web de ejemplo

https://wet-whitewater-expedition-travel.pages.dev/

## 3. Decide el dominio y el correo

Puedes empezar con la dirección `*.pages.dev` del plan gratuito. Si más adelante eliges un dominio propio, lo podemos registrar, es facil de hacer los puedes hacer tu mismo o te puedo ayudar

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
