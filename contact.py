"""Public contact settings and localized contact and legal copy."""
from html import escape

PHONE = '+39 339 702 33 64'
TEL = 'tel:+393397023364'
WHATSAPP = 'https://wa.me/393397023364'
EMAIL = ''  # Chris's confirmed public address.
INSTAGRAM = ''
YOUTUBE = ''
WEB3FORMS_KEY = ''  # Web3Forms public access key, not an email password.
EXAMPLE_EMAIL = 'chris@wet.example'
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
    setup = ' action="https://api.web3forms.com/submit" method="post"' if enabled else ''
    key = f'<input type="hidden" name="access_key" value="{escape(WEB3FORMS_KEY, quote=True)}">' if enabled else ''
    state = '' if enabled else ' disabled'
    note = '' if enabled else f'<p class="form-note" id="form-status">{t("form_pending")}</p>'
    described = '' if enabled else ' aria-describedby="form-status"'
    return f'''<form class="contact-form"{setup}{described}>
      {note}{key}
      <fieldset{state}>
        <label>{t('name')}<input name="name" autocomplete="name" maxlength="120" required></label>
        <label>{t('email')}<input type="email" name="email" autocomplete="email" maxlength="254" required></label>
        <label>{t('activity')}<select name="activity" required>
          <option value="">{t('choose')}</option>
          <option value="Mama Ganga River Trip">Mama Ganga River Trip</option>
          <option value="Other">{t('other')}</option>
        </select></label>
        <label>{t('message')}<textarea name="message" rows="5" maxlength="3000" required></textarea></label>
        <input type="hidden" name="subject" value="WET — New expedition enquiry">
        <p>{t('data_note')} <a href="{privacy_href}">{t('privacy')}</a></p>
        <button class="button" type="submit">{t('send')}</button>
      </fieldset>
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
    'data_note': ('Los datos del formulario se usarán para responder a tu consulta.', 'Form details will be used to reply to your enquiry.', 'I dati del modulo serviranno a rispondere alla tua richiesta.', 'Les données du formulaire serviront à répondre à votre demande.'),
    'form_pending': ('El envío se activará cuando esté configurado el correo de Chris. Mientras tanto, puedes llamarle o escribirle por WhatsApp.', 'The form will open once Chris’s inbox is configured. In the meantime, you can call or message him on WhatsApp.', 'Il modulo sarà attivo dopo la configurazione della casella di Chris. Nel frattempo puoi chiamarlo o scrivergli su WhatsApp.', 'Le formulaire sera activé une fois la boîte mail de Chris configurée. En attendant, vous pouvez l’appeler ou lui écrire sur WhatsApp.'),
    'legal_draft': ('Información provisional. Datos del titular y textos pendientes de validación.', 'Draft information. Operator details and wording are pending review.', 'Informazioni provvisorie. Dati del titolare e testi da verificare.', 'Informations provisoires. Identité de l’éditeur et textes à valider.'),
}

LEGAL_COPY = {
    'privacy.html': (
        ('Consultas por WhatsApp', 'Si nos escribes, usaremos tus datos de contacto y tu mensaje para gestionar la consulta. WhatsApp aplica su propia política de privacidad.', 'Formulario web', 'Antes de habilitar el envío se identificarán el responsable del tratamiento, el proveedor, la base jurídica, los plazos de conservación y el canal para ejercer derechos.'),
        ('WhatsApp enquiries', 'If you message us, we use your contact details and message to handle the enquiry. WhatsApp has its own privacy policy.', 'Web form', 'Before submissions are enabled, this page will identify the controller, the provider, the legal basis, retention periods and how to exercise your rights.'),
        ('Richieste via WhatsApp', 'Se ci scrivi, usiamo i recapiti e il messaggio per gestire la richiesta. WhatsApp applica la propria informativa sulla privacy.', 'Modulo web', 'Prima dell’attivazione saranno indicati il titolare del trattamento, il fornitore, la base giuridica, i tempi di conservazione e il canale per esercitare i diritti.'),
        ('Demandes par WhatsApp', 'Si vous nous écrivez, nous utilisons vos coordonnées et votre message pour traiter la demande. WhatsApp applique sa propre politique de confidentialité.', 'Formulaire web', 'Avant son activation, cette page précisera le responsable du traitement, le prestataire, la base juridique, les durées de conservation et le moyen d’exercer vos droits.'),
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
