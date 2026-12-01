"""Generate the eight static pages for GitHub Pages."""
from html import escape
from pathlib import Path

from content import COPY, LANGUAGES

ROOT = Path(__file__).resolve().parent
BRAND = 'Whitewater Expedition Travel'
CHRONICLE = 'https://blog.packrafting.cat/kayak-packraft-en-los-rios-alaknanda-ganges-india-mama-ganges-expedition'
ESERA = 'https://pirineorafting.com/expediciones-de-kayak-en-la-india/'
NAV = ('india', 'nosotros', 'expediciones', 'colaboradores', 'galeria', 'blog', 'contacto')


def home(locale):
    return 'index.html' if locale == 'es' else f'{locale}/index.html'


def partner_page(locale):
    return 'colaboradores.html' if locale == 'es' else f'{locale}/colaboradores.html'


def render(locale, index, is_partners):
    def t(key):
        return escape(COPY[key][index])

    def items(key):
        return t(key).split('|')

    base = '' if locale == 'es' else '../'
    section_home = 'index.html' if is_partners else ''
    nav = ''.join(
        f'<a href="colaboradores.html"{" aria-current=page" if is_partners else ""}>{label}</a>'
        if slug == 'colaboradores' else f'<a href="{section_home}#{slug}">{label}</a>'
        for slug, label in zip(NAV, items('nav'), strict=True)
    )
    route = partner_page if is_partners else home
    languages = ''.join(
        f'<a lang="{code}" hreflang="{code}" href="{base}{route(code)}"'
        f'{" aria-current=page" if code == locale else ""}>{name}</a>'
        for code, name in LANGUAGES.items()
    )
    alternate = ''.join(f'<link rel="alternate" hreflang="{code}" href="{base}{route(code)}">' for code in LANGUAGES)

    def picture(name, alt, classes=''):
        return f'<img class="{classes}" loading="lazy" decoding="async" src="{base}assets/{name}.webp" alt="{alt}">'

    if is_partners:
        partners = [
            ('Govin Kayak', 'https://kayakgalicia.es/'),
            ('Alfredo Govinda', 'https://aventuragredos.com/equipo/'),
            ('Packrafting.cat', 'https://packrafting.cat/'),
        ]
        cards = ''.join(
            f'<article><h2>{name}</h2><p>{desc}</p><a class="text-link" href="{url}">{t("partner_visit")}</a></article>'
            for (name, url), desc in zip(partners, items('partners_desc'), strict=True)
        )
        main = f'''
        <section class="partner-hero">
          <div class="wrap"><p class="eyebrow">WET</p><h1>{t('partners_title')}</h1><p>{t('partners_text')}</p></div>
        </section>
        <section class="wrap section partner-grid">{cards}</section>'''
    else:
        itinerary = ''.join(
            f'<div><dt>{day}</dt><dd>{description}</dd></div>'
            for day, description in zip(items('days'), items('itinerary'), strict=True)
        )
        facts = ''.join(f'<li>{fact}</li>' for fact in items('facts'))
        gallery = ''.join(
            f'<figure><a href="{base}assets/{name}.webp">{picture(name, caption)}</a><figcaption>{caption}</figcaption></figure>'
            for name, caption in zip(('group', 'rapids', 'camp', 'himalaya'), items('photos'), strict=True)
        )
        stories = ''.join(
            f'<article><p class="eyebrow">{source}</p><h3><a href="{url}">{title}</a></h3><p>{t("read_story")}</p></article>'
            for source, url, title in zip(('Packrafting.cat', 'Rafting Ésera'), (CHRONICLE, ESERA), items('stories'), strict=True)
        )
        main = f'''
        <section class="hero">
          <div class="wrap hero-inner">
            <p class="eyebrow">{BRAND}</p>
            <h1>{t('hero1')}<br><em>{t('hero2')}</em></h1>
            <p class="hero-copy">{t('hero_text')}</p>
            <div class="buttons"><a class="button primary" href="#india">{t('hero_india')}</a>
              <a class="button outline" href="#contacto">{t('hero_contact')}</a></div>
          </div>
          <div class="wrap hero-credit"><span>{t('hero_caption')}</span></div>
        </section>
        <section class="wrap section intro"><h2>{t('intro_title')}</h2><p>{t('intro')}</p></section>
        <section id="india" class="india section">
          <div class="wrap split">
            <div><p class="eyebrow">{t('india_label')}</p><h2>Mama Ganga<br>River Trip</h2>
              <p class="lead">{t('india_intro')}</p><ul class="facts">{facts}</ul>
              <h3>{t('plan_title')}</h3><p>{t('plan_note')}</p>
              <p><a class="text-link" href="{base}dossiers/mama-ganga-river-trip-{locale}.pdf" hreflang="{locale}">{t('dossier_link')}</a></p><dl class="itinerary">{itinerary}</dl>
              <details class="logistics"><summary>{t('extra_title')}</summary><p>{t('extra')}</p></details>
              <a class="button primary" href="#contacto">{t('hero_contact')}</a>
            </div>
            <figure class="map"><a href="{base}assets/map.webp">{picture('map', t('map_caption'))}</a><figcaption>{t('map_caption')}</figcaption></figure>
          </div>
        </section>
        <section id="nosotros" class="wrap section">
          <h2>{t('about_title')}</h2>
          <div class="people">
            <article>{picture('christian', 'Christian Cuozzo')}<div><h3>Christian Cuozzo</h3><p>{t('christian')}</p>
              <a class="text-link" href="https://www.instagram.com/chriscux/">@chriscux</a></div></article>
            <article>{picture('matilde-placeholder', t('matilde_note'))}<div><h3>Matilde</h3>
              <p class="draft">{t('matilde_note')}</p><p lang="la">Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec vitae arcu at erat viverra vulputate.</p></div></article>
          </div>
        </section>
        <section id="expediciones" class="expeditions section">
          <div class="wrap split"><div><p class="eyebrow">{t('india_label')} · 2026</p><h2>{t('exp_title')}</h2>
            <p class="lead">{t('exp_text')}</p><a class="text-link" href="{CHRONICLE}">{t('read_story')}</a></div>
            {picture('confluence', 'Devprayag')}</div>
        </section>
        <section id="galeria" class="wrap section"><h2>{t('gallery')}</h2><div class="gallery">{gallery}</div></section>
        <section id="blog" class="blog section"><div class="wrap"><h2>{t('blog_title')}</h2><div class="stories">{stories}</div></div></section>
        <section id="contacto" class="contact section"><div class="wrap"><h2>{t('contact_title')}</h2><p class="lead">{t('contact_text')}</p>
          <a class="button primary" href="https://wa.me/393397023364">{t('contact_button')}</a></div></section>'''
    return f'''<!doctype html>
<html lang="{locale}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t('partners_title') + ' · ' if is_partners else 'WET · '}{BRAND}</title>
<meta name="description" content="{t('partners_text') if is_partners else t('hero_text')}">
{alternate}
<link rel="icon" href="{base}assets/logo.webp" type="image/webp">
{f'<link rel="preload" as="image" href="{base}assets/hero.webp">' if not is_partners else ''}
<link rel="stylesheet" href="{base}assets/site.css">
<script src="{base}assets/site.js" defer></script>
</head>
<body>
<a class="skip" href="#main">{t('skip')}</a>
<header class="header"><div class="header-inner">
  <a class="brand" href="index.html" aria-label="WET · {t('home')}"><img src="{base}assets/logo.webp" width="56" height="43" alt="WET"><span>Whitewater<br>Expedition Travel</span></a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="navigation" hidden><span aria-hidden="true">☰</span> {t('menu')}</button>
  <nav id="navigation" aria-label="{t('menu')}">{nav}</nav>
  <details class="languages"><summary aria-label="{t('language')}">{locale.upper()}</summary><div>{languages}</div></details>
</div></header>
<main id="main">{main}</main>
<footer><div class="wrap"><span>WET · {BRAND}</span><a href="{section_home}#contacto">{items('nav')[-1]}</a></div></footer>
</body>
</html>
'''


def build():
    for index, locale in enumerate(LANGUAGES):
        for is_partners, route in ((False, home), (True, partner_page)):
            target = ROOT / route(locale)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render(locale, index, is_partners), encoding='utf-8')


if __name__ == '__main__':
    build()
