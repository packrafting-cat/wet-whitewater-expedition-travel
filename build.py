"""Generate the static pages for Cloudflare Pages from content/*.yml."""
from html import escape
from pathlib import Path

from contact import (
    EMAIL, EXAMPLE_ADDRESS, EXAMPLE_EMAIL, PHONE, TEL, WHATSAPP, contact_form, header_contacts, icon,
)
from content import COPY, EXPEDITION_PHOTOS, LANGUAGES, LEGAL_PAGES, LEGAL_SECTIONS, PHOTOS, SCHOOL, SETTINGS

ROOT = Path(__file__).resolve().parent
BRAND = 'Whitewater Expedition Travel'
CHRONICLE = 'https://blog.packrafting.cat/kayak-packraft-en-los-rios-alaknanda-ganges-india-mama-ganges-expedition'
ESERA = 'https://pirineorafting.com/expediciones-de-kayak-en-la-india/'
LEGAL_REFERENCES = {
    'privacy.html': ('RGPD · GDPR', 'https://eur-lex.europa.eu/eli/reg/2016/679/oj'),
    'cookies.html': ('Garante per la protezione dei dati personali', 'https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9677876'),
    'legal-notice.html': ('Directive (EU) 2015/2302', 'https://eur-lex.europa.eu/eli/dir/2015/2302/oj'),
}
NAV = ('india', 'valsesia', 'nosotros', 'expediciones', 'colaboradores', 'galeria', 'blog', 'contacto')


LOCALE_DIRS = {'en': '', 'es': 'en/es/', 'it': 'it/', 'fr': 'fr/'}


def page_path(locale, page):
    if locale == 'en' and page == 'galeria.html':
        return 'en/galeria.html'
    if page in LEGAL_PAGES:
        return (LOCALE_DIRS[locale] or 'en/') + 'legal/' + page
    return LOCALE_DIRS[locale] + page


def render(locale, index, page, target):
    def t(key):
        return escape(COPY[key][index], quote=True)

    def items(key):
        return t(key).split('|')

    school = SCHOOL[locale]
    def st(key):
        return escape(school[key])

    base = '../' * (len(Path(target).parts) - 1)
    section_home = '' if page == 'index.html' else base + page_path(locale, 'index.html')
    nav_items = []
    for slug, label in zip(NAV, items('nav'), strict=True):
        if slug in ('colaboradores', 'galeria'):
            nav_page = slug + '.html'
            href = base + page_path(locale, nav_page)
            current = ' aria-current="page"' if page == nav_page else ''
        else:
            href = f'{section_home}#{slug}'
            current = ''
        nav_items.append(f'<a href="{href}"{current}>{label}</a>')
    nav = ''.join(nav_items)

    languages = ''.join(
        f'<a lang="{code}" hreflang="{code}" href="{base}{page_path(code, page)}"'
        f'{" aria-current=page" if code == locale else ""}>{name}</a>'
        for code, name in LANGUAGES.items()
    )
    alternate = ''.join(f'<link rel="alternate" hreflang="{code}" href="{base}{page_path(code, page)}">' for code in LANGUAGES)

    def picture(name, alt, classes=''):
        return f'<img class="{classes}" loading="lazy" decoding="async" src="{base}assets/{name}.webp" alt="{alt}">'

    legal_titles = dict(zip(LEGAL_PAGES, ('privacy', 'cookies', 'legal_notice'), strict=True))
    legal_links = ''.join(
        f'<li><a href="{base}{page_path(locale, legal_page)}">{t(label)}</a></li>'
        for legal_page, label in legal_titles.items()
    )
    email = escape(EMAIL or EXAMPLE_EMAIL, quote=True)
    email_note = '' if EMAIL else f'<small>{t("email_example")}</small>'
    if page in LEGAL_PAGES:
        title = t(legal_titles[page])
        description = t('legal_draft')
        sections = LEGAL_SECTIONS[locale][page]
        legal_content = ''.join(f'<h2>{escape(heading)}</h2><p>{escape(body)}</p>' for heading, body in sections)
        reference, reference_url = LEGAL_REFERENCES[page]
        main = f'''
        <article class="wrap section legal-page">
          <h1>{title}</h1>
          <p class="form-note">{description}</p>
          {legal_content}
          <p><a class="text-link" href="{reference_url}" target="_blank" rel="noopener noreferrer">{reference}</a></p>
          <a class="text-link" href="{section_home}#contacto">{items('nav')[-1]}</a>
        </article>'''
    elif page == 'colaboradores.html':
        partners = [
            ('Packrafting.cat', 'https://packrafting.cat/', 'partner-packrafting'),
            ('Govin Kayak', 'https://kayakgalicia.es/', 'partner-govin'),
            (t('partner_example'), '', 'partner-example'),
        ]
        descriptions = [*items('partners_desc'), 'Lorem ipsum dolor sit amet, consectetur adipiscing elit.']
        cards = []
        for (name, url, photo), desc in zip(partners, descriptions, strict=True):
            link = f'<a class="text-link" href="{url}" target="_blank" rel="noopener noreferrer">{t("partner_visit")}</a>' if url else ''
            details = f'<p>{desc}</p>' if url else f'<p lang="la">{desc}</p>'
            cards.append(f'<article>{picture(photo, "")}<div><h2>{name}</h2>{details}{link}</div></article>')
        main = f'''
        <section class="partner-hero">
          <div class="wrap"><h1>{t('partners_title')}</h1><p>{t('partners_text')}</p></div>
        </section>
        <section class="wrap section partner-grid">{''.join(cards)}</section>'''
        title, description = t('partners_title'), t('partners_text')
    elif page == 'galeria.html':
        photos = ('hero', 'gallery/aerial-kayaks-cliff', 'group', 'rapids', 'camp', 'himalaya', *EXPEDITION_PHOTOS)
        captions = [*items('aerial_photos'), *items('photos'), *items('expedition_photos')]
        gallery = ''.join(
            f'<figure><a href="{base}assets/{name}.webp">{picture(name, caption)}</a>'
            f'<figcaption>{caption}</figcaption></figure>'
            for name, caption in zip(photos, captions, strict=True)
        )
        school_gallery = ''.join(
            f'<figure><a href="{base}assets/{name}.webp">{picture(name, escape(caption))}</a><figcaption>{escape(caption)}</figcaption></figure>'
            for name, caption in zip((*(f'gallery/{photo}' for photo in PHOTOS), 'valsesia-1', 'valsesia-2', 'valsesia-3'), (*school['photos'], t('school_photo_1'), t('school_photo_2'), t('school_photo_3')), strict=True)
        )
        main = f'''
        <section class="gallery-page section">
          <div class="wrap"><p class="eyebrow">{t('india_label')}</p><h1>{t('gallery')}</h1></div>
          <div class="gallery">{gallery}</div>
          <div class="wrap section"><h2>{st("gallery")}</h2></div><div class="gallery">{school_gallery}</div>
        </section>'''
        title, description = t('gallery'), t('india_intro')
    else:
        itinerary = ''.join(
            f'<div><dt>{day}</dt><dd>{description}</dd></div>'
            for day, description in zip(items('days'), items('itinerary'), strict=True)
        )
        facts = ''.join(f'<li>{fact}</li>' for fact in items('facts'))
        title, description = 'WET', t('hero_text')
        stories = ''.join(
            f'<article><p class="eyebrow">{source}</p><h3><a href="{url}" target="_blank" rel="noopener noreferrer">{title}</a></h3><p>{t("read_story")}</p></article>'
            for source, url, title in zip(('Packrafting.cat', 'Rafting Ésera'), (CHRONICLE, ESERA), items('stories'), strict=True)
        )
        clinics = ''.join(f'<article class="programme-card"><h4>{escape(name)}</h4><p class="price">{price} €</p></article>' for name, price in zip(school['clinic_names'], SETTINGS['clinic_prices'], strict=True))
        topics = ''.join(f'<article class="programme-card"><h4>{escape(name)}</h4><p>{escape(desc)}</p></article>' for name, desc in school['topics'])
        includes = ''.join(f'<li>{escape(item)}</li>' for item in school['includes'])
        trips = ''.join(f'<article class="programme-card"><h3>{escape(name)}</h3><p><strong>{escape(season)}</strong></p><p>{escape(level)}</p><a class="text-link" href="#contacto">{t("hero_contact")}</a></article>' for name, season, level in school['trips'])
        main = f'''
        <section class="hero">
          <div class="wrap hero-inner">
            <p class="eyebrow">{BRAND}</p>
            <h1>{t('hero1')}<br><em>{t('hero2')}</em></h1>
            <div class="buttons"><a class="button primary" href="#india">{t('hero_india')}</a>
              <a class="button outline" href="#contacto">{t('hero_contact')}</a></div>
            <p class="hero-copy">{t('hero_text')}</p>
          </div>
          <div class="wrap hero-credit"><span>{t('hero_caption')}</span></div>
        </section>
        <section class="wrap section intro"><h2>{t('intro_title')}</h2><p>{t('intro')}</p></section>
        <section id="india" class="india section">
          <div class="wrap split">
            <div><p class="eyebrow">{t('india_label')}</p><h2>Mama Ganga<br>River Trip</h2>
              <p class="lead">{t('india_intro')}</p><ul class="facts">{facts}</ul>
              <h3>{t('plan_title')}</h3><p>{t('plan_note')}</p>
              <p><a class="text-link" href="{base}dossiers/mama-ganga-river-trip-{locale}.pdf" hreflang="{locale}" target="_blank" rel="noopener noreferrer">{t('dossier_link')}</a></p><dl class="itinerary">{itinerary}</dl>
              <details class="logistics"><summary>{t('extra_title')}</summary><p>{t('extra')}</p></details>
              <a class="button primary" href="#contacto">{t('hero_contact')}</a>
            </div>
            <figure class="map"><a href="{base}assets/map.webp">{picture('map', t('map_caption'))}</a><figcaption>{t('map_caption')}</figcaption></figure>
          </div>
        </section>
        <section id="valsesia" class="section valsesia">
          <div class="wrap">
            <div class="valsesia-copy">
              <h2>{t('school_title')}</h2>
              <p class="lead">{t('school_intro')}</p>
              <p>{t('school_detail')}</p>
              <div class="buttons">
                <a class="button primary" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">{t('school_cta')}</a>
                <a class="text-link" href="{escape(SETTINGS['valsesia_album'], quote=True)}" target="_blank" rel="noopener noreferrer">{t('school_album')}</a>
              </div>
            </div>
            <div class="valsesia-photos">
              {picture('gallery/school-aerial', escape(school['photos'][1]))}
              {picture('gallery/school-rapid', escape(school['photos'][2]))}
              {picture('gallery/school-training', escape(school['photos'][6]))}
            </div>
            <div class="programme">
              <h3>{st('clinics')}</h3><div class="programme-grid">{clinics}</div>
              <h3>{st('where')}</h3><p>{st('details')}</p>
              <h3>{st('goals')}</h3><div class="programme-grid">{topics}</div>
              <article class="week-course programme-card">
                {picture('gallery/school-kayaks', escape(school['photos'][5]))}
                <div><h3>{st('week')}</h3><p class="price">{SETTINGS['week_price']} €</p><p>{st('week_text')}</p><ul>{includes}</ul><a class="button primary" href="#contacto">{t('hero_contact')}</a></div>
              </article>
              <div class="programme-download"><a class="button primary" href="{base}dossiers/valsesia-kayak-technique-{locale}.pdf" hreflang="{locale}" target="_blank" rel="noopener noreferrer">{st('pdf')}</a></div>
            </div>
          </div>
        </section>
        <section id="nosotros" class="wrap section">
          <h2>{t('about_title')}</h2>
          <div class="people">
            <article>{picture('christian', 'Christian Cuozzo')}<div><h3>Christian Cuozzo</h3><p>{t('christian')}</p>
              <a class="text-link" href="https://www.instagram.com/chriscux/" target="_blank" rel="noopener noreferrer">@chriscux</a></div></article>
            <article>{picture('matilde-placeholder', t('matilde_note'))}<div><h3>Matilde</h3>
              <p class="draft">{t('matilde_note')}</p><p lang="la">Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec vitae arcu at erat viverra vulputate.</p></div></article>
          </div>
        </section>
        <section id="expediciones" class="expeditions section">
          <div class="wrap split"><div><p class="eyebrow">{t('india_label')} · 2026</p><h2>{t('exp_title')}</h2>
            <p class="lead">{t('exp_text')}</p><a class="text-link" href="{CHRONICLE}" target="_blank" rel="noopener noreferrer">{t('read_story')}</a></div>
            {picture('confluence', 'Devprayag')}</div>
          <div class="wrap programme international"><h2>{st('travel')}</h2><p>{st('travel_intro')}</p>
            <div class="programme-grid trips-grid">{trips}</div><p>{st('travel_note')}</p>
            <div class="valsesia-photos">{picture('gallery/trip-sunset', escape(school['photos'][7]))}{picture('gallery/trip-logistics', escape(school['photos'][8]))}{picture('gallery/trip-whitewater', escape(school['photos'][9]))}</div>
          </div>
        </section>
        <section id="galeria" class="wrap section gallery-preview">
          <a class="gallery-cover" href="{base}{page_path(locale, 'galeria.html')}">
            {picture('gallery/aerial-kayaks-cliff', '')}<div><h2>{t('gallery')}</h2><span class="button primary">{t('open_gallery')}</span></div>
          </a>
        </section>
        <section id="blog" class="blog section"><div class="wrap"><h2>{t('blog_title')}</h2><div class="stories">{stories}</div></div></section>
        <section id="contacto" class="contact section">
          <div class="wrap contact-layout">
            <div class="contact-info">
              <h2>{t('contact_title')}</h2><p class="lead">{t('contact_text')}</p>
              <a class="button primary" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">{t('contact_button')}</a>
              <ul class="contact-methods">
                <li><a href="{TEL}" target="_blank" rel="noopener noreferrer" aria-label="{t('call')} {PHONE}">{icon('phone')}{PHONE}</a></li>
                <li><a href="mailto:{email}" target="_blank" rel="noopener noreferrer" aria-label="{t('email') if EMAIL else t('email_example')}: {email}">{icon('email')}{email}</a>{email_note}</li>
              </ul>
            </div>
            {contact_form(t, base + page_path(locale, 'privacy.html'))}
          </div>
        </section>'''
    return f'''<!doctype html>
<html lang="{locale}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {BRAND}</title>
<meta name="description" content="{description}">
{alternate}
{'<meta name="robots" content="noindex">' if page in LEGAL_PAGES else ''}
<link rel="icon" href="{base}assets/logo.webp" type="image/webp">
{f'<link rel="preload" as="image" href="{base}assets/hero.webp" media="(width < 52rem)"><link rel="preload" as="image" href="{base}assets/hero-desktop.webp" media="(min-width: 52rem)">' if page == 'index.html' else ''}
<link rel="stylesheet" href="{base}assets/site.css">
<script src="{base}assets/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{t('skip')}</a>
<header class="header"><div class="header-inner">
  <a class="brand" href="{base}{page_path(locale, 'index.html')}" aria-label="WET · {t('home')}"><img src="{base}assets/logo.webp" width="56" height="43" alt="WET"><span>Whitewater<br>Expedition Travel</span></a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="navigation" aria-label="{t('menu')}" hidden><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
  <nav id="navigation" aria-label="{t('menu')}">{nav}</nav>
  {header_contacts(t, section_home + "#contacto", base)}
  <details class="languages"><summary aria-label="{t('language')}">{locale.upper()}</summary><div>{languages}</div></details>
</div></header>
<main id="main">{main}</main>
<footer class="footer"><div class="wrap footer-grid">
  <div>
    <a class="footer-logo" href="{base}{page_path(locale, 'index.html')}"><img src="{base}assets/logo.webp" width="72" height="55" alt="WET"></a>
    <p>{t('hero_text')}</p>
    <p>Christian Cuozzo</p>
  </div>
  <div><h2>{t('legal_info')}</h2><ul>{legal_links}</ul></div>
  <div><h2>{t('find_us')}</h2>
    <p class="footer-example">{t('address_example')}</p>
    <p>{EXAMPLE_ADDRESS}</p>
    <ul><li><a href="mailto:{email}">{email}</a></li><li><a href="{TEL}" target="_blank" rel="noopener noreferrer">{PHONE}</a></li><li><a href="{section_home}#contacto">{items('nav')[-1]}</a></li></ul>
  </div>
</div></footer>
<a class="whatsapp-float" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer" aria-label="{t('contact_button')}">
  <img src="{base}assets/whatsapp.svg" width="31" height="31" alt="">
</a>
</body>
</html>
'''


def build():
    for index, locale in enumerate(LANGUAGES):
        for page in ('index.html', 'colaboradores.html', 'galeria.html', *LEGAL_PAGES):
            target = page_path(locale, page)
            destinations = [target]
            if locale == 'en' and page in ('index.html', 'colaboradores.html'):
                destinations.append('en/' + page)
            for path in destinations:
                output = ROOT / path
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text('\n'.join(line.rstrip() for line in render(locale, index, page, path).splitlines()) + '\n', encoding='utf-8')


if __name__ == '__main__':
    build()
