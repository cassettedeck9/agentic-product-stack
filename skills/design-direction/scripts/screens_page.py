#!/usr/bin/env python3
"""Put the options side by side as detailed black and white phone screens. Standard library only.

Usage: python3 screens_page.py --plan plan.json --screens folder --out new-folder

The folder holds one small HTML file for each option: option-1.html to option-5.html, or
option-6.html for the sixth. Each has only what goes inside the phone. If the plan gives an option a
critical companion, it's drawn from option-1-also-1.html.
"""
from __future__ import annotations
import argparse
from html import escape
from html.parser import HTMLParser
import importlib.util
import json
from pathlib import Path
import re
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location('wire_plans', Path(__file__).with_name('render_wires.py'))
assert _spec and _spec.loader
wires = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(wires)
WireError, require = wires.WireError, wires.require

ICONS = {
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>', 'plus': '<path d="M12 5v14M5 12h14"/>', 'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'list': '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>', 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
    'next': '<path d="M9 5l7 7-7 7"/>', 'back': '<path d="M15 5l-7 7 7 7"/>', 'up': '<path d="M6 15l6-6 6 6"/>', 'down': '<path d="M6 9l6 6 6-6"/>',
    'return': '<path d="M4 9h11a5 5 0 010 10h-4M8 5L4 9l4 4"/>', 'more': '<path d="M6 12h.01M12 12h.01M18 12h.01"/>',
    'clock': '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>', 'calendar': '<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M8 3v4M16 3v4"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M18.4 5.6L17 7M7 17l-1.4 1.4"/>',
    'home': '<path d="M4 11l8-7 8 7v8a1 1 0 01-1 1h-5v-6h-4v6H5a1 1 0 01-1-1z"/>', 'search': '<circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/>',
    'person': '<circle cx="12" cy="8" r="4"/><path d="M4.5 20a7.5 7.5 0 0115 0"/>', 'bell': '<path d="M6 16V11a6 6 0 0112 0v5l1.5 2h-15zM10 21h4"/>',
    'heart': '<path d="M12 20s-7.5-4.6-7.5-10A4.2 4.2 0 0112 7.5 4.2 4.2 0 0119.5 10c0 5.4-7.5 10-7.5 10z"/>', 'star': '<path d="M12 4l2.5 5.2 5.7.8-4.1 4 1 5.7-5.1-2.7-5.1 2.7 1-5.7-4.1-4 5.7-.8z"/>',
    'photo': '<rect x="4" y="5" width="16" height="14" rx="3"/><circle cx="9" cy="10" r="1.5"/><path d="M5 17l5-4 3 2 3-3 4 4"/>', 'message': '<path d="M5 5h14a1 1 0 011 1v9a1 1 0 01-1 1h-7l-4 4v-4H5a1 1 0 01-1-1V6a1 1 0 011-1z"/>',
    'edit': '<path d="M5 19l1-4L16 5l3 3L9 18z"/>', 'trash': '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13"/>', 'lock': '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
    'share': '<path d="M12 15V4M8 8l4-4 4 4M6 12v7h12v-7"/>', 'warning': '<path d="M12 4l9 16H3zM12 10v4M12 17h.01"/>', 'place': '<path d="M12 21s-6-6-6-11a6 6 0 0112 0c0 5-6 11-6 11z"/><circle cx="12" cy="10" r="2"/>',
}
TAGS = {'div', 'span', 'p', 'b', 'small', 'i', 'ul', 'li', 'br'}
ATTRS = {'class', 'style', 'data-section', 'data-icon', 'data-size'}
PAINT = re.compile(r'(?:^|;)\s*(?:color|background|border|outline|box-shadow|text-shadow|text-decoration|fill|stroke|accent|caret|column-rule)[\w-]*\s*:([^;]*)')
PLAIN = {'none', 'transparent', 'inherit', 'currentcolor', 'white', 'black', 'gray', 'grey', 'solid', 'dashed', 'dotted', 'inset', 'auto', 'center', 'underline'}


class Screen(HTMLParser):
    """Copy one option's HTML, keeping only what a picture of a screen needs."""
    def __init__(self, name: str):
        super().__init__(convert_charrefs=True)
        self.name, self.out, self.open, self.sections = name, [], [], []

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if tag != 'br':
            self.handle_endtag(tag)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        where = f'{self.name}, line {self.getpos()[0]}'
        require(tag in TAGS, f'{where}: <{tag}> isn\'t allowed. Use {", ".join(sorted(TAGS))}. These are pictures, not a working app.')
        got = {k: v or '' for k, v in attrs}
        require(set(got) <= ATTRS, f'{where}: take out {", ".join(sorted(set(got)-ATTRS))}.')
        style = got.get('style', '').lower()
        for color in re.findall(r'#([0-9a-f]+)', style):
            rgb = color[:3] if len(color) in (3, 4) else {color[i:i+2] for i in (0, 2, 4)}
            require(len(set(rgb)) == 1, f'{where}: #{color} is a color. Keep to black, white and gray.')
        named = [w for value in PAINT.findall(style) for w in re.findall(r'(?<![#\w])[a-z]{3,}', value) if w not in PLAIN]
        require(not re.search(r'(rgb|hsl|hwb|lab|lch|oklab|oklch|color|url|image|gradient)\w*\(|@import|\\', style) and not named,
                f'{where}: keep to black, white and gray, with no pictures or links in a style.')
        if 'data-icon' in got:
            require(tag == 'i' and got['data-icon'] in ICONS, f'{where}: no icon called "{got["data-icon"]}". Use <i data-icon="…"> with: {", ".join(ICONS)}.')
            size = got.get('data-size', '22')
            require(size.isdigit() and 10 <= int(size) <= 80, f'{where}: data-size is 10 to 80.')
            self.out.append(f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[got["data-icon"]]}</svg>')
            self.open.append('icon')
            return
        if 'data-section' in got:
            self.sections.append(got['data-section'])
        self.out.append('<' + tag + ''.join(f' {k}="{escape(v)}"' for k, v in got.items()) + '>')
        if tag != 'br':
            self.open.append(tag)

    def handle_endtag(self, tag: str) -> None:
        expected = self.open.pop() if self.open else None
        require(tag == ('i' if expected == 'icon' else expected), f'{self.name}, line {self.getpos()[0]}: </{tag}> doesn\'t match what\'s open.')
        if expected != 'icon':
            self.out.append(f'</{tag}>')

    def handle_data(self, data: str) -> None:
        self.out.append(escape(data))


def read_screen(path: Path, concept: dict[str, Any], registry: dict[str, Any]) -> tuple[str, list[str]]:
    """Return the safe HTML, and the names of this option's sections that aren't on the screen."""
    require(path.is_file(), f'There\'s no {path.name} in {path.parent}.')
    screen = Screen(path.name)
    screen.feed(path.read_text(encoding='utf-8')); screen.close()
    require(not screen.open, f'{path.name}: these are still open at the end: {", ".join(screen.open)}.')
    wanted = [s['section'] for s in concept['sections']]
    unknown = sorted(set(screen.sections)-set(wanted))
    require(not unknown, f'{path.name}: data-section "{", ".join(unknown)}" isn\'t one of this option\'s sections in the plan.')
    require(bool(screen.sections), f'{path.name}: mark its sections with data-section, so people can talk about them.')
    return ''.join(screen.out), [registry[s]['name'] for s in wanted if s not in screen.sections]


def phone(content: str, time: str) -> str:
    return f'<div class="phone"><div class="status"><span>{escape(time)}</span><div class="battery"></div></div><div class="screen">{content}</div><div class="home"></div></div>'


def page(title: str, body: str) -> str:
    css = (ROOT/'assets/wires/screens.css').read_text(encoding='utf-8')
    return f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><style>{css}</style></head><body>{body}</body></html>\n'


def make(plan: dict[str, Any], folder: Path, out: Path) -> dict[str, Any]:
    wires.validate(plan)
    registry, concepts = plan['section_registry'], plan['concepts']
    screens = [read_screen(folder/f'{c["id"]}.html', c, registry) for c in concepts]
    also = [[read_screen(folder/f'{c["id"]}-also-{n}.html', x, registry)[0] for n, x in enumerate(c.get('critical_companions', []), 1)] for c in concepts]
    time = str(plan.get('time', '9:41'))
    require(not out.exists() and not out.is_symlink(), 'Output folder already exists. Use a new one; nothing was overwritten.')
    out.mkdir(parents=True)
    cards = []
    for i, (c, (content, missing)) in enumerate(zip(concepts, screens)):
        number, name = c['id'].split('-')[-1], escape(c['name'])
        notes = f'<p>{escape(c["hypothesis"])}</p><p><b>The catch:</b> {escape(c["tradeoff"])}</p>'
        if missing:
            notes += f'<p><b>Not on this screen:</b> {escape(", ".join(missing))}</p>'
        cards.append(f'<article>{phone(content, time)}<h2><a href="{c["id"]}.html">{number}. {name}</a></h2>{notes}</article>')
        nav = ['<a href="index.html">All of them</a>'] if len(concepts) > 1 else []
        if i: nav.append(f'<a href="{concepts[i-1]["id"]}.html">Previous</a>')
        if i+1 < len(concepts): nav.append(f'<a href="{concepts[i+1]["id"]}.html">Next</a>')
        parts = ''.join(f'<li><b>{escape(registry[s["section"]]["name"])}:</b> {escape(registry[s["section"]]["purpose"])}</li>' for s in c['sections'])
        companions = ''.join(f'<div class="one"><div class="named">{phone(drawn, time)}</div><div><h2>Also: {escape(x["name"])}</h2><p>{escape(x["why_decision_relevant"])}</p></div></div>'
                             for x, drawn in zip(c.get('critical_companions', []), also[i]))
        body = (f'<nav>{"".join(nav)}</nav><h1>{number}. {name}</h1><div class="one"><div class="named">{phone(content, time)}</div><div><h2>The idea</h2>{notes}'
                f'<h2>Its parts, from top to bottom</h2><ul>{parts}</ul>'
                f'<h2>Say what you think</h2><p>What works, what doesn’t, and what should carry into the next design? Say it in the chat, and use the names here.</p></div></div>{companions}')
        (out/f'{c["id"]}.html').write_text(page(f'{number}. {c["name"]}', body), encoding='utf-8')
    if plan['kind'] == 'exploration':
        cards.append('<article><div class="yours">Drawn after<br>you react</div><h2>6. Yours</h2><p>Made from what you like in the first five.</p></article>')
    body = (f'<h1>{escape(plan["title"])}</h1><p class="about">{escape(plan["scenario"])}</p><div class="options">{"".join(cards)}</div>')
    (out/'index.html').write_text(page(plan['title'], body), encoding='utf-8')
    (out/'plan.json').write_text(json.dumps(plan, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    return {'ok': True, 'output': str(out.resolve()), 'options': len(concepts),
            'not_on_screen': {c['id']: missing for c, (_, missing) in zip(concepts, screens) if missing},
            'notice': 'Pictures of screens, not a working app. Look at the page before you show it.'}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--plan', required=True, type=Path)
    parser.add_argument('--screens', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(make(wires.read_plan(args.plan), args.screens, args.out), indent=2)); return 0
    except (WireError, OSError, ValueError, TypeError) as exc:
        print(json.dumps({'ok': False, 'error': str(exc)}), file=sys.stderr); return 2


if __name__ == '__main__':
    raise SystemExit(main())
