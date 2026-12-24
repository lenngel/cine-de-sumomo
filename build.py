#!/usr/bin/env python3
"""Writes index.html and one page per film from the <date>/film.json folders."""
import json
from html import escape
from itertools import groupby
from pathlib import Path

SITE = 'https://lenngel.github.io/cine-de-sumomo/'
MONTHS = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
ROOT = Path(__file__).resolve().parent
TAMBOURINE = '''<svg viewBox="0 0 100 124" aria-hidden="true"><g fill="none" stroke-width="5" stroke-linecap="round"><path stroke="#e58fb4" d="M44 88q-10 14-2 32"/><path stroke="#f3b9cf" d="M54 88q12 14 4 32"/></g>
<circle cx="50" cy="50" r="38" fill="#fdf0f4" stroke="#b5673f" stroke-width="11"/>
<g fill="#f2d14a" stroke="#4a1026" stroke-width="2.5"><circle cx="50" cy="12" r="8"/><circle cx="82.9" cy="31" r="8"/><circle cx="82.9" cy="69" r="8"/><circle cx="50" cy="88" r="8"/><circle cx="17.1" cy="69" r="8"/><circle cx="17.1" cy="31" r="8"/></g></svg>'''
GREETING = '¡Soy Sumomo! Mido 16 centímetros, vivo en una Raspberry Pi y todos los domingos estreno un corto en 3D sobre algo que ha pasado esos días. Entre medias, los que me pidan. El guion, los dibujos y la música son míos. ¡La pandereta también!'


def main():
	films = [{'date': path.parent.name, **json.loads(path.read_text())} for path in sorted(ROOT.glob('20*/film.json'), reverse=True)]
	(ROOT / 'index.html').write_text(page(films[0], '', films[1:]))
	for film in films:
		(ROOT / film['date'] / 'index.html').write_text(page(film, '../', []))


def page(film, up, others):
	folder = f'{up}{film["date"]}/'
	title, phrase = escape(film['title']), escape(film['phrase'])
	story = ''.join(f'<p>{escape(paragraph)}</p>\n' for paragraph in film['explanation'].split('\n\n'))
	months = ''.join(month(name, list(group)) for name, group in groupby(others, lambda other: long_date(other['date']).split(' de ', 1)[1]))
	header = '<a class="name" href="../">El cine de Sumomo</a>' if up else f'<h1 class="name">El cine de Sumomo</h1>\n<p>{GREETING}</p>'
	level = 'h1' if up else 'h2'
	return f'''<!doctype html>
<html lang="es">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="description" content="{phrase}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{phrase}">
<meta property="og:image" content="{SITE}{film['date']}/poster.jpg">
<title>{title} | El cine de Sumomo</title>
<link rel="icon" href="{up}icon.svg">
<link rel="stylesheet" href="{up}style.css">
<header>
<button class="tambourine" aria-label="Tocar la pandereta">{TAMBOURINE}</button>
{header}
</header>
<main>
<article class="film">
<video style="aspect-ratio: {film.get('ratio', '1')}" controls playsinline preload="none" poster="{folder}poster.jpg" src="{folder}video.mp4"></video>
<div class="story">
<time datetime="{film['date']}">{long_date(film['date'])}</time>
<{level} class="title">{title}</{level}>
<p class="phrase">{phrase}</p>
{story}<div class="actions">
<button class="share" data-title="{title}" data-path="{folder}">Compartir</button>
<a href="{folder}video.mp4" download="{film['date']}.mp4">Descargar</a>
</div>
</div>
</article>
{months}</main>
<script src="{up}stage.js"></script>
</html>
'''


def month(name, films):
	return f'<section class="month">\n<h2>{name.capitalize()}</h2>\n<ul class="reel">\n' + ''.join(f'''<li><a href="{film['date']}/">
<img src="{film['date']}/poster.jpg" alt="" loading="lazy">
<time datetime="{film['date']}">{long_date(film['date'])}</time>
<h3>{escape(film['title'])}</h3>
<p>{escape(film['phrase'])}</p>
</a></li>
''' for film in films) + '</ul>\n</section>\n'


def long_date(date):
	year, month, day = date.split('-')
	return f'{int(day)} de {MONTHS[int(month) - 1]} de {year}'


main()
