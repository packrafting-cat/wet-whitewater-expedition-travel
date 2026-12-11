"""Public contact settings and localized contact and legal copy."""
from html import escape

PHONE = '+39 339 702 33 64'
TEL = 'tel:+393397023364'
WHATSAPP = 'https://wa.me/393397023364'
EMAIL = 'wetexpeditions@gmail.com'  # Confirmed public address.
INSTAGRAM = ''
YOUTUBE = ''
WEB3FORMS_KEY = '94e3a2cd-61ed-44ff-b62a-8f4305f615d2'  # Web3Forms public access key, not an email password.
EXAMPLE_EMAIL = EMAIL
EXAMPLE_ADDRESS = 'Via del Fiume 8 · 00000 Valle del Fiume, Italia'
LEGAL_PAGES = ('privacy.html', 'cookies.html', 'legal-notice.html')

ICONS = {
    'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.1-8.7A2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7l.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5l2.8.7a2 2 0 0 1 1.8 2.1z"/>',
    'email': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m3 6 9 7 9-7"/>',
    'instagram': '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
    'youtube': '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 5 3-5 3z"/>',
}


def icon(name):
    return f'<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def icon_link(name, label, url):
    if url:
        new_tab = ' target="_blank" rel="noopener noreferrer"' if url.startswith(('https://', 'http://', 'mailto:')) else ''
        return f'<a class="header-icon" href="{escape(url, quote=True)}"{new_tab} aria-label="{label}">{icon(name)}</a>'
    return f'<span class="header-icon pending" title="{label}" aria-label="{label}" role="img">{icon(name)}</span>'


def header_contacts(t, contact_href, base):
    return f'''<div class="header-contacts">
      <a class="header-phone" href="{TEL}" target="_blank" rel="noopener noreferrer" aria-label="{t('call')} {PHONE}">{icon('phone')}<span>{PHONE}</span></a>
      <a class="header-icon header-whatsapp" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer" aria-label="{t('contact_button')}">
        <img src="{base}assets/whatsapp.svg" width="22" height="22" alt="">
      </a>
      {icon_link('email', t('email'), 'mailto:' + EMAIL) if EMAIL else icon_link('email', t('email'), contact_href)}
      {icon_link('instagram', 'Instagram' if INSTAGRAM else 'Instagram · ' + t('pending'), INSTAGRAM)}
      {icon_link('youtube', 'YouTube' if YOUTUBE else 'YouTube · ' + t('pending'), YOUTUBE)}
    </div>'''


def contact_form(t, privacy_href):
    enabled = bool(WEB3FORMS_KEY)
    setup = ' action="https://api.web3forms.com/submit" method="post" data-mode="web3forms"' if enabled else f' action="mailto:{EMAIL}" method="post" enctype="text/plain" data-mode="email"'
    key = f'<input type="hidden" name="access_key" value="{escape(WEB3FORMS_KEY, quote=True)}">' if enabled else ''
    state = ''
    note = '' if enabled else f'<p class="form-note" id="form-status">{t("form_pending")}</p>'
    feedback = f'''<div class="submission-feedback">
      <div id="form-status" class="form-status" role="status" aria-live="polite" aria-atomic="true" tabindex="-1"
           data-sending="{t("form_sending")}" data-success="{t("form_success")}" data-error="{t("form_error")}"></div>
      <button type="button" class="button new-enquiry" hidden>{t("form_new")}</button>
    </div>''' if enabled else ''
    described = ' aria-describedby="form-status"'
    return f'''<form class="contact-form"{setup}{described}>
      {note}{key}
      <fieldset{state}>
        <label>{t('name')}<input name="name" autocomplete="name" maxlength="120" required></label>
        <label>{t('email')}<input type="email" name="email" autocomplete="email" maxlength="254" required></label>
        <label>{t('activity')}<select name="activity" required>
          <option value="">{t('choose')}</option>
          <option value="Mama Ganga River Trip">Mama Ganga River Trip</option>
          <option value="Valsesia kayak clinic">Valsesia · {t("clinic")}</option>
          <option value="One week kayaking">{t("week_course")}</option>
          <option value="Galicia and Portugal">{t("galicia")}</option>
          <option value="Peru — Marañón">{t("peru")}</option>
          <option value="Norway">{t("norway")}</option>
          <option value="Other">{t('other')}</option>
        </select></label>
        <label>{t('message')}<textarea name="message" rows="5" maxlength="3000" required></textarea></label>
        <input type="hidden" name="subject" value="WET — Website enquiry">
        <input type="hidden" name="from_name" value="WET · Whitewater Expedition Travel">
        <input type="hidden" name="redirect" value="https://web3forms.com/success">
        {'<input type="checkbox" name="botcheck" hidden tabindex="-1">' if enabled else ''}
        <p>{t('data_note')} <a href="{privacy_href}">{t('privacy')}</a></p>
        <button class="button" type="submit" data-idle="{t('send')}" data-sending="{t('form_sending')}" data-sent="{t('form_sent')}"><span class="submit-label">{t('send') if enabled else t('open_email')}</span></button>
      </fieldset>
      {feedback}
    </form>'''


CONTACT_COPY = {
    'legal_info': ('Información legal', 'Legal information', 'Informazioni legali', 'Informations légales'),
    'privacy': ('Política de privacidad', 'Privacy policy', 'Informativa sulla privacy', 'Politique de confidentialité'),
    'cookies': ('Política de cookies', 'Cookie policy', 'Informativa sui cookie', 'Politique de cookies'),
    'legal_notice': ('Aviso legal', 'Legal notice', 'Note legali', 'Mentions légales'),
    'find_us': ('Encuéntranos', 'Find us', 'Dove trovarci', 'Nous trouver'),
    'address_example': ('Dirección ficticia de ejemplo', 'Fictional example address', 'Indirizzo di esempio fittizio', 'Adresse fictive à titre d’exemple'),
    'call': ('Llamar a Chris', 'Call Chris', 'Chiama Chris', 'Appeler Chris'),
    'email': ('Correo electrónico', 'Email', 'Email', 'Adresse e-mail'),
    'email_example': ('Correo de ejemplo', 'Example email', 'E-mail di esempio', 'E-mail d’exemple'),
    'pending': ('pendiente', 'coming soon', 'in arrivo', 'à venir'),
    'name': ('Nombre', 'Name', 'Nome', 'Nom'),
    'activity': ('Actividad', 'Activity', 'Attività', 'Activité'),
    'choose': ('Elige una actividad', 'Choose an activity', 'Scegli un’attività', 'Choisissez une activité'),
    'other': ('Otra consulta', 'Other enquiry', 'Altra richiesta', 'Autre demande'),
    'message': ('Mensaje', 'Message', 'Messaggio', 'Message'),
    'send': ('Enviar consulta', 'Send enquiry', 'Invia richiesta', 'Envoyer la demande'),
    'data_note': ('Los datos se enviarán mediante Web3Forms a wetexpeditions@gmail.com para responder a tu consulta.', 'Your details will be sent through Web3Forms to wetexpeditions@gmail.com to reply to your enquiry.', 'I dati verranno inviati tramite Web3Forms a wetexpeditions@gmail.com per rispondere alla tua richiesta.', 'Vos données seront envoyées via Web3Forms à wetexpeditions@gmail.com pour répondre à votre demande.'),
    'form_sent': ('Consulta enviada', 'Enquiry sent', 'Richiesta inviata', 'Demande envoyée'),
    'form_new': ('Enviar otra consulta', 'Send another enquiry', 'Invia un’altra richiesta', 'Envoyer une autre demande'),
    'form_sending': ('Enviando consulta…', 'Sending enquiry…', 'Invio in corso…', 'Envoi en cours…'),
    'form_success': ('¡Gracias! Hemos recibido tu consulta.', 'Thank you! Your enquiry has been submitted.', 'Grazie! La tua richiesta è stata inviata.', 'Merci ! Votre demande a été envoyée.'),
    'form_error': ('No se ha podido confirmar el envío. Inténtalo de nuevo o escríbenos por correo o WhatsApp.', 'Delivery could not be confirmed. Try again or contact us by email or WhatsApp.', 'Non è stato possibile confermare l’invio. Riprova o contattaci via email o WhatsApp.', 'L’envoi n’a pas pu être confirmé. Réessayez ou contactez-nous par e-mail ou WhatsApp.'),
    'form_pending': ('Mientras activamos el envío directo, el formulario abre tu aplicación de correo con la consulta preparada. Pulsa enviar allí.', 'Until direct delivery is activated, the form opens your email app with the enquiry ready. Send it there.', 'In attesa dell’invio diretto, il modulo apre la tua app email con il messaggio pronto. Invialo da lì.', 'En attendant l’envoi direct, le formulaire ouvre votre application e-mail avec le message préparé. Envoyez-le depuis celle-ci.'),
    'open_email': ('Preparar correo', 'Prepare email', 'Prepara email', 'Préparer le courriel'),
    'clinic': ('Curso de kayak', 'Kayak clinic', 'Corso kayak', 'Stage de kayak'),
    'week_course': ('Semana de kayak', 'One week kayaking', 'Settimana di kayak', 'Semaine de kayak'),
    'galicia': ('Galicia y Portugal', 'Galicia and Portugal', 'Galizia e Portogallo', 'Galice et Portugal'),
    'peru': ('Perú · Marañón', 'Peru · Marañón', 'Perù · Marañón', 'Pérou · Marañón'),
    'norway': ('Noruega', 'Norway', 'Norvegia', 'Norvège'),
    'legal_draft': ('Información provisional. Datos del titular y textos pendientes de validación.', 'Draft information. Operator details and wording are pending review.', 'Informazioni provvisorie. Dati del titolare e testi da verificare.', 'Informations provisoires. Identité de l’éditeur et textes à valider.'),
}

LEGAL_COPY = {
    'privacy.html': (
        ('Consultas por WhatsApp', 'Si nos escribes, usaremos tus datos de contacto y tu mensaje para gestionar la consulta. WhatsApp aplica su propia política de privacidad.', 'Formulario web', 'El formulario utiliza Web3Forms para enviar nombre, correo, actividad y mensaje a wetexpeditions@gmail.com. Para consultas de privacidad, escribe a ese correo. La identidad jurídica del titular y los plazos de conservación están pendientes de validación.'),
        ('WhatsApp enquiries', 'If you message us, we use your contact details and message to handle the enquiry. WhatsApp has its own privacy policy.', 'Web form', 'The form uses Web3Forms to forward your name, email, activity and message to wetexpeditions@gmail.com. Contact that address for privacy enquiries. The operator’s legal identity and retention periods remain to be validated.'),
        ('Richieste via WhatsApp', 'Se ci scrivi, usiamo i recapiti e il messaggio per gestire la richiesta. WhatsApp applica la propria informativa sulla privacy.', 'Modulo web', 'Il modulo usa Web3Forms per inviare nome, email, attività e messaggio a wetexpeditions@gmail.com. Per richieste sulla privacy scrivi a tale indirizzo. Identità giuridica del titolare e tempi di conservazione da verificare.'),
        ('Demandes par WhatsApp', 'Si vous nous écrivez, nous utilisons vos coordonnées et votre message pour traiter la demande. WhatsApp applique sa propre politique de confidentialité.', 'Formulaire web', 'Le formulaire utilise Web3Forms pour transmettre nom, e-mail, activité et message à wetexpeditions@gmail.com. Pour les questions de confidentialité, écrivez à cette adresse. L’identité juridique de l’éditeur et les durées de conservation restent à valider.'),
    ),
    'cookies.html': (
        ('Uso en la web', 'El código de WET no instala cookies de analítica ni de publicidad. El inventario de cookies del alojamiento está pendiente de revisión.', 'Enlaces externos', 'Sitios como WhatsApp, Instagram o YouTube pueden aplicar sus propias políticas al abrirlos.'),
        ('Use on this site', 'The WET site code does not set analytics or advertising cookies. Hosting cookies are pending review.', 'External links', 'Sites such as WhatsApp, Instagram and YouTube may apply their own policies when you open them.'),
        ('Uso sul sito', 'Il codice del sito WET non installa cookie di analisi o pubblicitari. I cookie dell’hosting sono da verificare.', 'Link esterni', 'Siti come WhatsApp, Instagram e YouTube possono applicare le proprie informative quando li apri.'),
        ('Utilisation sur le site', 'Le code du site WET ne dépose pas de cookies de mesure d’audience ou de publicité. Les cookies de l’hébergement restent à vérifier.', 'Liens externes', 'WhatsApp, Instagram et YouTube peuvent appliquer leurs propres politiques lorsque vous ouvrez leurs sites.'),
    ),
    'legal-notice.html': (
        ('Titular del sitio', 'Whitewater Expedition Travel es el nombre del proyecto. La identidad legal, el domicilio y los datos registrales están pendientes de confirmación.', 'Información de las expediciones', 'Consulta las fechas, el precio, los requisitos y las condiciones de cada salida directamente con Chris.'),
        ('Site operator', 'Whitewater Expedition Travel is the project name. The legal identity, address and registration details are pending confirmation.', 'Expedition information', 'Confirm dates, prices, requirements and booking terms for each trip directly with Chris.'),
        ('Titolare del sito', 'Whitewater Expedition Travel è il nome del progetto. Identità legale, sede e dati di registrazione sono da confermare.', 'Informazioni sulle spedizioni', 'Verifica date, costi, requisiti e condizioni di prenotazione di ogni uscita direttamente con Chris.'),
        ('Éditeur du site', 'Whitewater Expedition Travel est le nom du projet. L’identité légale, l’adresse et les données d’immatriculation restent à confirmer.', 'Informations sur les expéditions', 'Vérifiez les dates, les prix, les conditions et les prérequis de chaque sortie directement avec Chris.'),
    ),
}
