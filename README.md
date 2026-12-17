# Tu identidad digital paso a paso

Chris, la idea es que la gente encuentre **WET · Whitewater Expedition Travel**, entienda cómo son tus expediciones de kayak en aguas bravas y sepa cómo contactar contigo. Podemos empezar con la expedición a la India, un correo del proyecto y los canales que quieras atender.

## 1. Elige el nombre y decide si quieres un dominio

Usa **WET · Whitewater Expedition Travel** como nombre de referencia en la web, el dossier y las redes. Podemos empezar con la dirección de pruebas y buscar un dominio propio cuando quieras dar el paso. Si te interesa un `.com`, buscaremos uno fácil de escribir y recordar. Si decides registrarlo, que quede a tu nombre o al del negocio.

## 2. Crea un correo para el proyecto

El correo público confirmado de WET es **wetexpeditions@gmail.com**. Si prefieres una dirección con tu propio dominio, podemos valorar un servicio como Google Workspace. Elige el buzón que quieras usar para responder a consultas y activa la verificación en dos pasos.

## 3. Revisa la web de pruebas

**[Ver la web de pruebas de WET](https://wet-whitewater-expedition-travel.pages.dev/)**

La primera versión está en castellano, inglés, italiano y francés. Presenta Mama Ganga River Trip, el equipo, los colaboradores y la galería. Al revisarla, fíjate en si queda claro cómo es el viaje, a quién va dirigido y cómo escribirte por WhatsApp.

### Dossier de Mama Ganga River Trip

El dossier amplía el programa de la expedición al Himalaya indio. Estas versiones son borradores. Antes de compartirlas como oferta, revisaremos el itinerario, las fechas, el precio, los servicios incluidos y el nivel de kayak requerido.

[Castellano](dossiers/mama-ganga-river-trip-es.pdf) · [English](dossiers/mama-ganga-river-trip-en.pdf) · [Italiano](dossiers/mama-ganga-river-trip-it.pdf) · [Français](dossiers/mama-ganga-river-trip-fr.pdf)

## 4. Presenta WET en Instagram

Puedes dar a conocer WET desde [@chriscux](https://www.instagram.com/chriscux/) o abrir un perfil propio para el proyecto. Pon el enlace de la web en la bio y explica en una línea qué expediciones organizas. Para empezar, puedes publicar una presentación, una galería de la India y un vídeo que enseñe cómo es un día de río y campamento.

## 5. Valora un Perfil de Empresa en Google

Si la actividad cumple los requisitos, un perfil en Google puede reunir el enlace a la web, los datos de contacto, fotos y reseñas de participantes. Tiene sentido valorarlo cuando esté claro desde dónde opera WET y cómo atiende en persona a sus clientes. [Guía del Perfil de Empresa en Google](https://support.google.com/business/answer/3038177?hl=es)

## 6. Presenta el proyecto en sitios afines

Podemos compartir WET con escuelas de kayak, clubes y comunidades de aguas bravas. Govin Kayak y Packrafting.cat son buenos puntos de partida. La crónica del Alaknanda y el Ganges en el blog de Packrafting.cat también puede llevar a los lectores al dossier y al contacto de WET.

## 7. Mide qué funciona

Cuando tengamos la dirección definitiva, podemos dar de alta la web en Google Search Console para ver cómo la encuentra la gente. Al principio también basta con preguntar a quienes escriban si han llegado por Instagram, una crónica o una recomendación.

## 8. Decide cuándo ampliar la web

Con una primera expedición bien explicada ya hay un enlace que compartir. Cuando haya más destinos o fechas confirmadas, podemos dar a cada viaje su propia ficha con nivel, temporada, itinerario y servicios incluidos. Si empieza a haber varias salidas abiertas a la vez, podemos valorar un calendario o un sistema de reservas.

## Qué necesito de ti para seguir

1. Confirma el nombre público de WET y si te interesa reservar un dominio propio.
2. Elige el correo y el perfil de Instagram que quieres usar. Confirma el número de WhatsApp para las consultas.
3. Revisa el programa de la India y confirma qué datos podemos publicar sobre la próxima salida.
4. Revisa tu presentación y pásame la foto y el texto de Matilde, junto con los créditos de las imágenes que quieras usar.

## Activación del formulario de contacto

Los cuatro formularios están configurados para Web3Forms con la clave pública facilitada por el titular. Envían nombre, correo, actividad y mensaje; muestran confirmación localizada únicamente tras el éxito de la API. Tras desplegar, realizar una consulta de prueba y confirmar recepción en wetexpeditions@gmail.com. Validar los datos legales del titular y los plazos de conservación.

El programa de Valsesia está disponible en castellano, inglés, italiano (original) y francés en dossiers/valsesia-kayak-technique-{idioma}.pdf. La información web traducida se mantiene en content/*.yml.

## Editar los textos de la web

Los textos ya no están en el código. Están en la carpeta `content/`:

- `content/es.yml`, `en.yml`, `it.yml` y `fr.yml`: todos los textos de cada idioma, ordenados por secciones de la página.
- `content/settings.yml`: teléfono, correo, redes, dirección, precios y enlace del álbum, comunes a todos los idiomas.

Se pueden editar desde **Pages CMS** (https://app.pagescms.org), que muestra formularios en lugar de archivos, o a mano en GitHub. La configuración del editor está en `.pages.yml`.

Al guardar, la GitHub Action «Generar la web» ejecuta `build.py`, sube el HTML y Cloudflare Pages lo publica en uno o dos minutos. Si un texto no es válido (un campo vacío, un pie de foto de más o de menos…), la acción falla con un mensaje que indica el archivo y el campo, y la web publicada no cambia.

Ten en cuenta que cada idioma se edita por separado: un cambio en castellano no se traslada solo a los demás idiomas.

Para generar las páginas en local: `pip install -r requirements.txt` y `python build.py`.
