"""Render the guest guide's static cards from events.json, or check for drift."""
import argparse
import json
import re
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / 'public'
PAGE = PUBLIC / 'index.html'


def render(event):
    end = date.fromisoformat(event['end']).isoformat()
    link = urlsplit(event['url'])
    if link.scheme != 'https' or not link.hostname:
        raise ValueError(event['url'])
    image = event['image']
    if not re.fullmatch(r'images/[\w.-]+', image) or not (PUBLIC / image).is_file():
        raise ValueError(image)
    url, when, title, venue = (escape(event[k]) for k in ('url', 'when', 'title', 'venue'))
    if not all([when.strip(), title.strip(), venue.strip()]):
        raise ValueError(event)
    return (
        f'<a class="event-card" data-end="{end}" href="{url}" rel="noopener noreferrer">'
        f'<img class="event-photo" loading="lazy" decoding="async" width="480" height="480" alt="" src="{image}">'
        f'<span class="event-copy"><small>{when}</small><strong>{title}</strong><span>{venue}</span></span>'
        '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><use href="#ico-external"></use></svg></a>'
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    events = json.loads((ROOT / 'events.json').read_text(encoding='utf8'))
    if len({(e['title'], e['end']) for e in events}) != len(events):
        raise ValueError('Duplicate event')
    source = PAGE.read_text(encoding='utf8')
    marker = '<div class="date-events">'
    before, rest = source.split(marker)
    _, after = rest.split('</div>', 1)
    cards = ''.join('\n        ' + render(e) for e in events)
    result = before + marker + cards + '\n      </div>' + after
    for path in re.findall(r'src="(images/[^"]+)"', result):
        if not (PUBLIC / path).is_file():
            raise FileNotFoundError(path)
    if args.check and result != source:
        raise SystemExit('Guest cards are stale. Run python3 events.py')
    if result != source:
        PAGE.write_text(result, encoding='utf8')
    print(f'{len(events)} guest cards, local images present')


if __name__ == '__main__':
    main()
