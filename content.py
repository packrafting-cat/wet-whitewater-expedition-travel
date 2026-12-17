"""Load the editable copy from content/*.yml.

Texts live in one YAML file per language (content/es.yml, en.yml, it.yml, fr.yml)
and shared data in content/settings.yml. They can be edited by hand or through
Pages CMS (.pages.yml). This module checks them and exposes them to build.py.
"""
import re
from pathlib import Path

import yaml

CONTENT = Path(__file__).resolve().parent / 'content'
LANGUAGES = {'es': 'Español', 'en': 'English', 'it': 'Italiano', 'fr': 'Français'}
LEGAL_PAGES = ('privacy.html', 'cookies.html', 'legal-notice.html')
LEGAL_SECTIONS_KEYS = {'privacy.html': 'privacy_sections', 'cookies.html': 'cookies_sections',
                       'legal-notice.html': 'legal_notice_sections'}

# Photo files are fixed in code; captions come from the YAML in the same order.
EXPEDITION_PHOTOS = tuple(f'gallery/{name}' for name in (
    'rock-garden', 'himalayan-beach', 'kayaks-in-canyon', 'turquoise-canyon',
    'paddlers-at-eddy', 'packrafts-at-camp', 'river-camp', 'campfire',
    'mountain-sunset', 'river-briefing',
    'kayaks-between-boulders', 'rapid-from-above', 'paddlers-in-formation',
    'rocky-channel', 'yellow-packrafts', 'downstream-view', 'paddle-raised',
    'green-kayak-in-canyon', 'red-kayak-at-shore', 'riverside-boulder',
    'river-camp-from-water', 'boats-on-gravel', 'boats-ready-by-river',
    'packraft-near-shore', 'carrying-river-gear', 'by-the-shuttle',
    'paddling-past-riverside-building', 'kayaks-beneath-cliff',
    'scouting-the-rapid', 'paddlers-on-the-bank',
))
PHOTOS = ('school-river', 'school-aerial', 'school-rapid', 'school-drop', 'school-waterfall',
          'school-kayaks', 'school-training', 'trip-sunset', 'trip-logistics', 'trip-whitewater')

# Lists whose length is tied to something fixed in the page (photos, links, prices).
FIXED_LENGTHS = {
    'nav': 8, 'aerial_photos': 2, 'photos': 4, 'expedition_photos': len(EXPEDITION_PHOTOS),
    'school_photos': len(PHOTOS), 'stories': 2, 'partners_desc': 2, 'clinic_names': 3,
}
SCHOOL_KEYS = ('clinics', 'clinic_names', 'where', 'details', 'goals', 'topics', 'week', 'week_text',
               'includes', 'pdf', 'travel', 'travel_intro', 'trips', 'travel_note', 'gallery', 'photos')


class ContentError(ValueError):
    pass


class _Loader(yaml.SafeLoader):
    """YAML 1.2-style booleans: only true/false, so words like «No» or «On» stay text."""


_Loader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != 'tag:yaml.org,2002:bool']
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}
_Loader.add_implicit_resolver(
    'tag:yaml.org,2002:bool', re.compile(r'^(?:true|True|TRUE|false|False|FALSE)$'), list('tTfF'))


def _text(value, where):
    """Return a non-empty string, rejecting values YAML turned into booleans or nulls."""
    if isinstance(value, bool) or value is None:
        raise ContentError(f'{where}: el texto está vacío o no es válido (escríbelo entre comillas)')
    if isinstance(value, (int, float)):
        value = str(value)
    if not isinstance(value, str) or not value.strip():
        raise ContentError(f'{where}: el texto está vacío')
    if '|' in value:
        raise ContentError(f'{where}: no uses el carácter «|»')
    return value.strip()


def _texts(values, where, length=None):
    if not isinstance(values, list) or not values:
        raise ContentError(f'{where}: debe ser una lista con al menos un elemento')
    if length is not None and len(values) != length:
        raise ContentError(f'{where}: debe tener exactamente {length} elementos y tiene {len(values)}')
    return [_text(v, f'{where}[{i + 1}]') for i, v in enumerate(values)]


def _records(values, fields, where):
    if not isinstance(values, list) or not values:
        raise ContentError(f'{where}: debe ser una lista con al menos un elemento')
    out = []
    for i, item in enumerate(values):
        if not isinstance(item, dict):
            raise ContentError(f'{where}[{i + 1}]: formato no válido')
        out.append(tuple(_text(item.get(f), f'{where}[{i + 1}].{f}') for f in fields))
    return out


def _load_yaml(path):
    try:
        data = yaml.load(path.read_text(encoding='utf-8'), Loader=_Loader)
    except FileNotFoundError:
        raise ContentError(f'Falta el archivo {path.name}') from None
    except yaml.YAMLError as error:
        raise ContentError(f'{path.name}: YAML no válido: {error}') from None
    if not isinstance(data, dict):
        raise ContentError(f'{path.name}: formato no válido')
    return data


def load_locale(locale):
    """Return (flat copy dict, school dict, legal sections dict) for one language."""
    path = CONTENT / f'{locale}.yml'
    data = _load_yaml(path)
    flat = {}
    for section, block in data.items():
        if not isinstance(block, dict):
            raise ContentError(f'{path.name}: la sección «{section}» no es válida')
        for key, value in block.items():
            if key in flat:
                raise ContentError(f'{path.name}: la clave «{key}» está repetida')
            flat[key] = (section, value)

    def get(key):
        if key not in flat:
            raise ContentError(f'{path.name}: falta «{key}»')
        section, value = flat.pop(key)
        return value, f'{path.name} › {section} › {key}'

    copy, school, legal = {}, {}, {}
    value, where = get('itinerary')
    itinerary = _records(value, ('day', 'text'), where)
    copy['days'] = '|'.join(day for day, _ in itinerary)
    copy['itinerary'] = '|'.join(text for _, text in itinerary)

    value, where = get('topics')
    school['topics'] = _records(value, ('title', 'text'), where)
    value, where = get('trips')
    school['trips'] = _records(value, ('name', 'season', 'level'), where)
    for key in ('clinic_names', 'includes'):
        value, where = get(key)
        school[key] = _texts(value, where, FIXED_LENGTHS.get(key))
    value, where = get('school_photos')
    school['photos'] = _texts(value, where, FIXED_LENGTHS['school_photos'])
    value, where = get('school_gallery')
    school['gallery'] = _text(value, where)
    for key in SCHOOL_KEYS:
        if key not in school:
            value, where = get(key)
            school[key] = _text(value, where)

    for page, key in LEGAL_SECTIONS_KEYS.items():
        value, where = get(key)
        legal[page] = _records(value, ('title', 'text'), where)

    for key in list(flat):
        value, where = get(key)
        if isinstance(value, list):
            copy[key] = '|'.join(_texts(value, where, FIXED_LENGTHS.get(key)))
        else:
            copy[key] = _text(value, where)
    return copy, school, legal


def load_settings():
    data = _load_yaml(CONTENT / 'settings.yml')
    try:
        contact, prices, links = data['contacto'], data['precios'], data['enlaces']
        phone = _text(contact['phone'], 'settings.yml › contacto › phone')
        email = _text(contact['email'], 'settings.yml › contacto › email')
        clinic_prices = prices['clinic_prices']
        week_price = prices['week_price']
        album = _text(links['valsesia_album'], 'settings.yml › enlaces › valsesia_album')
    except KeyError as error:
        raise ContentError(f'settings.yml: falta {error}') from None
    digits = ''.join(c for c in phone if c.isdigit())
    if len(digits) < 8:
        raise ContentError('settings.yml › contacto › phone: número no válido')
    if '@' not in email:
        raise ContentError('settings.yml › contacto › email: correo no válido')
    if (not isinstance(clinic_prices, list) or len(clinic_prices) != FIXED_LENGTHS['clinic_names']
            or not all(isinstance(p, (int, float)) and not isinstance(p, bool) for p in clinic_prices)):
        raise ContentError('settings.yml › precios › clinic_prices: deben ser 3 números')
    if not isinstance(week_price, (int, float)) or isinstance(week_price, bool):
        raise ContentError('settings.yml › precios › week_price: debe ser un número')
    return {
        'phone': phone, 'email': email,
        'instagram': (contact.get('instagram') or '').strip(),
        'youtube': (contact.get('youtube') or '').strip(),
        'address': _text(contact.get('address'), 'settings.yml › contacto › address'),
        'digits': digits,
        'clinic_prices': tuple(_price(p) for p in clinic_prices),
        'week_price': _price(week_price),
        'valsesia_album': album,
    }


def _price(value):
    return str(int(value)) if float(value).is_integer() else str(value)


def load():
    copies, school, legal = [], {}, {}
    for locale in LANGUAGES:
        c, s, l = load_locale(locale)
        copies.append(c)
        school[locale], legal[locale] = s, l
    keys = set(copies[0])
    for locale, c in zip(LANGUAGES, copies):
        if set(c) != keys:
            diff = sorted(keys ^ set(c))
            raise ContentError(f'{locale}.yml no tiene las mismas claves que es.yml: {", ".join(diff)}')
    copy = {key: tuple(c[key] for c in copies) for key in keys}
    return copy, school, legal


COPY, SCHOOL, LEGAL_SECTIONS = load()
SETTINGS = load_settings()
