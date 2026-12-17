"""Contact settings (from content/settings.yml) and contact markup."""
from html import escape

from content import LEGAL_PAGES, SETTINGS

PHONE = SETTINGS['phone']
TEL = 'tel:+' + SETTINGS['digits']
WHATSAPP = 'https://wa.me/' + SETTINGS['digits']
EMAIL = SETTINGS['email']
INSTAGRAM = SETTINGS['instagram']
YOUTUBE = SETTINGS['youtube']
WEB3FORMS_KEY = '94e3a2cd-61ed-44ff-b62a-8f4305f615d2'  # Web3Forms public access key, not an email password.
EXAMPLE_EMAIL = EMAIL
EXAMPLE_ADDRESS = SETTINGS['address']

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


