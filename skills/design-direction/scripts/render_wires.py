#!/usr/bin/env python3
"""Validate and render low-fidelity wire documents; Python 3.10+, standard library only.

No server, dependencies, state toolbar, bank actions, microphone or application code.
Uses plain boxes and text; choose a different drawing tool when its vocabulary is too narrow.
"""
from __future__ import annotations
import argparse
from html import escape
import json
from pathlib import Path
import re
import sys
import textwrap
from typing import Any

class WireError(ValueError):
    """Invalid document plan or unsafe output request."""

def require(ok: bool, message: str) -> None:
    if not ok:
        raise WireError(message)

def text(value: Any, name: str) -> str:
    require(isinstance(value, str) and bool(value.strip()), f'{name} must be nonempty text.')
    require(len(value) <= 12000, f'{name} is too long for a rough wire.')
    return value

def lines(value: Any, name: str) -> list[str]:
    require(isinstance(value, list), f'{name} must be a list.')
    for item in value:
        text(item, name)
    return value

def validate_sections(items: Any, registry: dict[str, Any]) -> None:
    require(isinstance(items, list) and bool(items), 'sections must be a nonempty list.')
    seen: set[str] = set()
    for item in items:
        require(isinstance(item, dict), 'Each section must be an object.')
        sid = item.get('section')
        require(isinstance(sid, str) and sid in registry, 'Unknown section ID.')
        require(sid not in seen, 'Repeat a section through its groups, not duplicate section IDs.')
        seen.add(sid)
        body = lines(item.get('body', []), 'section.body')
        groups = item.get('groups', [])
        require(isinstance(groups, list), 'groups must be a list.')
        for group in groups:
            require(isinstance(group, dict), 'Each group must be an object.')
            text(group.get('label'), 'group.label')
            require(bool(lines(group.get('body'), 'group.body')), 'A group needs meaningful content.')
        require(bool(body or groups), 'A section needs meaningful content.')

def validate(plan: Any) -> dict[str, Any]:
    require(isinstance(plan, dict) and plan.get('schema_version') == 2, 'Expected wire plan schema_version 2.')
    kind = plan.get('kind')
    require(kind in ('exploration', 'synthesis'), 'kind must be exploration or synthesis.')
    text(plan.get('title'), 'title')
    text(plan.get('scenario'), 'scenario')
    lines(plan.get('fixtures'), 'fixtures')
    registry = plan.get('section_registry')
    require(isinstance(registry, dict) and bool(registry), 'section_registry is required.')
    names: set[str] = set()
    for sid, data in registry.items():
        require(isinstance(sid, str) and bool(re.fullmatch(r'[a-z][a-z0-9-]*', sid)), 'Use simple stable section IDs.')
        require(isinstance(data, dict), 'Section registry entries must be objects.')
        name = text(data.get('name'), 'section name')
        require(len(name) <= 48, 'Use a short, sayable section name.')
        key = ' '.join(name.casefold().split())
        require(key not in names, 'Section names must be distinct.')
        names.add(key)
        text(data.get('purpose'), 'section purpose')
    reqs = plan.get('essential_requirements')
    require(isinstance(reqs, list) and bool(reqs), 'essential_requirements is required.')
    req_ids: set[str] = set()
    for r in reqs:
        require(isinstance(r, dict), 'Requirements must be objects.')
        rid = text(r.get('id'), 'requirement id')
        require(rid not in req_ids, 'Duplicate requirement ID.')
        req_ids.add(rid); text(r.get('text'), 'requirement text')
    concepts = plan.get('concepts')
    expected = [f'option-{i}' for i in range(1, 6)] if kind == 'exploration' else ['option-6']
    require(isinstance(concepts, list) and len(concepts) == len(expected), f'{kind} requires {len(expected)} concept(s).')
    require(all(isinstance(c, dict) for c in concepts), 'Concepts must be objects.')
    require([c.get('id') for c in concepts] == expected, f'Use stable IDs in order: {expected}')
    titles: set[str] = set()
    for concept in concepts:
        name = text(concept.get('name'), 'concept name')
        require(name.casefold() not in titles, 'Concept names must be distinct.')
        titles.add(name.casefold())
        text(concept.get('hypothesis'), 'hypothesis'); text(concept.get('tradeoff'), 'tradeoff')
        covers = lines(concept.get('covers'), 'covers')
        require(req_ids.issubset(set(covers)), f'{concept["id"]} omits an essential requirement.')
        require(set(covers).issubset(req_ids), 'covers contains an unknown requirement ID.')
        validate_sections(concept.get('sections'), registry)
        companions = concept.get('critical_companions', [])
        require(isinstance(companions, list), 'critical_companions must be a list.')
        if len(companions) > 2:
            text(concept.get('state_expansion_approval'), 'Actual user state-expansion approval')
        for companion in companions:
            require(isinstance(companion, dict), 'Companions must be objects.')
            text(companion.get('name'), 'companion name')
            text(companion.get('why_decision_relevant'), 'why_decision_relevant')
            validate_sections(companion.get('sections'), registry)
    return plan

def read_plan(path: Path) -> dict[str, Any]:
    require(path.stat().st_size <= 2 * 1024 * 1024, 'Plan exceeds 2 MiB.')
    return validate(json.loads(path.read_text(encoding='utf-8')))

def wrapped(value: str, width: int) -> list[str]:
    result: list[str] = []
    for line in value.splitlines() or ['']:
        result.extend(textwrap.wrap(line, width=width, break_long_words=True, break_on_hyphens=False) or [''])
    return result

def svg_text(x: int, y: int, rows: list[str], size: int = 14, weight: str = 'normal', step: int = 20) -> str:
    return '\n'.join(f'<text x="{x}" y="{y+i*step}" font-size="{size}" font-weight="{weight}">{escape(row)}</text>' for i, row in enumerate(rows))

def wire_svg(plan: dict[str, Any], concept: dict[str, Any], *, companion: dict[str, Any] | None = None) -> str:
    number = concept['id'].split('-')[-1]
    title = f'Option {number} — {concept["name"]}'
    subtitle = 'ROUGH STRUCTURE · REVIEW LABELS AT RIGHT'
    if companion:
        subtitle = 'CRITICAL COMPANION · ' + companion['name']
    sections = companion['sections'] if companion else concept['sections']
    chunks: list[str] = []
    header_rows = wrapped(title, 48)
    chunks.append(svg_text(20, 28, header_rows, 19, 'bold', 25))
    y0 = 40 + len(header_rows)*25
    subrows = wrapped(subtitle, 65)
    chunks.append(svg_text(20, y0, subrows, 11, 'normal', 16))
    y = y0 + len(subrows)*16 + 24
    top = y - 12
    for section in sections:
        sname = plan['section_registry'][section['section']]['name']
        body = [r for value in section.get('body', []) for r in wrapped(value, 36)]
        groups = []
        for g in section.get('groups', []):
            rows = [r for value in g['body'] for r in wrapped(value, 38)]
            label_rows = wrapped(g['label'], 38)
            gh = 24 + len(label_rows)*19 + len(rows)*19
            groups.append((label_rows, rows, gh))
        height = max(60, len(wrapped(sname,21))*18+40, 24 + len(body)*20 + sum(g[2]+12 for g in groups))
        chunks.append(f'<rect x="28" y="{y}" width="342" height="{height}" fill="white" stroke="#333" stroke-width="1"/>')
        cy=y+25
        chunks.append(svg_text(42, cy, body)); cy+=len(body)*20
        for label_rows, rows, gh in groups:
            chunks.append(f'<rect x="42" y="{cy-7}" width="314" height="{gh}" fill="white" stroke="#999" stroke-dasharray="4 3"/>')
            chunks.append(svg_text(52, cy+12, label_rows, 13, 'bold', 19))
            chunks.append(svg_text(52, cy+12+len(label_rows)*19, rows, 13, 'normal', 19))
            cy+=gh+12
        chunks.append(f'<line x1="374" y1="{y+18}" x2="390" y2="{y+18}" stroke="#777"/>')
        chunks.append(svg_text(398,y+23,wrapped(sname,21),13,'bold',18))
        chunks.append(svg_text(398,y+28+len(wrapped(sname,21))*18,['review annotation'],10,'normal',14))
        y+=height+22
    height = max(650, y+44)
    outer = f'<rect x="18" y="{top}" width="362" height="{y-top-10}" fill="none" stroke="#aaa"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="590" height="{height}" viewBox="0 0 590 {height}" role="img" aria-labelledby="title desc">'
            f'<title id="title">{escape(title)}</title><desc id="desc">Low-fidelity structure. Named sections are review annotations, not customer-facing headings.</desc>'
            f'<rect width="590" height="{height}" fill="white"/><g font-family="monospace" fill="#222">{outer}'+''.join(chunks)+
            svg_text(20,height-18,['Document wire only · no live actions · same logical width across options'],11)+'\n</g></svg>\n')

STYLE = '''body{font-family:system-ui,sans-serif;margin:0;background:#fff;color:#222;line-height:1.5}main{padding:28px;max-width:1700px;margin:auto}h1{margin:0 0 8px;font-size:28px}h2{font-size:19px;margin:0 0 10px}h3{font-size:15px}p{max-width:85ch}a{color:inherit;text-underline-offset:3px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:22px;margin-top:28px}.card{border:1px solid #ccc;padding:18px}.wire{display:block;width:100%;height:auto;border-top:1px solid #ddd;margin-top:14px}.focus{max-width:850px}.focus .wire{max-width:720px}.meta{font-size:14px;color:#444}.note{border-left:3px solid #777;padding-left:14px}.sections{font-size:13px}nav{display:flex;gap:20px;flex-wrap:wrap;margin:18px 0}@media(max-width:600px){main{padding:16px}.card{padding:12px}}@media print{main{padding:12px}.grid{display:block}.card{break-after:page;border:0}.wire{max-width:640px}}'''

def page(title: str, body: str) -> str:
    return f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><style>{STYLE}</style></head><body><main>{body}</main></body></html>\n'

def render(plan: dict[str, Any], out: Path) -> dict[str, Any]:
    validate(plan)
    require(not out.exists() and not out.is_symlink(), 'Output directory already exists. Use a new revision directory; no files were overwritten.')
    out.mkdir(parents=True)
    cards=[]
    for i,c in enumerate(plan['concepts']):
        cid=c['id']; num=cid.split('-')[-1]; heading=f'Option {num} — {c["name"]}'
        (out/f'{cid}.svg').write_text(wire_svg(plan,c),encoding='utf-8')
        labels=' · '.join(plan['section_registry'][s['section']]['name'] for s in c['sections'])
        overview=(f'<article class="card"><h2><a href="{cid}.html">{escape(heading)}</a></h2>'
                  f'<p class="meta">{escape(c["hypothesis"])}</p><img class="wire" src="{cid}.svg" alt="{escape(heading,quote=True)} rough wire">'
                  f'<p class="meta"><strong>Tradeoff:</strong> {escape(c["tradeoff"])}</p>'
                  f'<p class="sections"><strong>Sayable sections:</strong> {escape(labels)}</p></article>')
        cards.append(overview)
        companions=[]
        for j,state in enumerate(c.get('critical_companions',[]),1):
            fname=f'{cid}-critical-{j}.svg'
            (out/fname).write_text(wire_svg(plan,c,companion=state),encoding='utf-8')
            companions.append(f'<p><a href="{fname}">Critical companion: {escape(state["name"])}</a> — {escape(state["why_decision_relevant"])}</p>')
        nav=['<a href="index.html">All options</a>']
        if i: nav.append(f'<a href="{plan["concepts"][i-1]["id"]}.html">Previous option</a>')
        if i+1<len(plan['concepts']): nav.append(f'<a href="{plan["concepts"][i+1]["id"]}.html">Next option</a>')
        body=(f'<div class="focus"><nav>{"".join(nav)}</nav><h1>{escape(heading)}</h1>'
              f'<p>{escape(c["hypothesis"])}</p><p class="meta"><strong>Shared scenario:</strong> {escape(plan["scenario"])}</p>'
              f'<img class="wire" src="{cid}.svg" alt="{escape(heading,quote=True)} rough wire">'
              f'<p><strong>Tradeoff:</strong> {escape(c["tradeoff"])}</p><p><strong>Section names:</strong> {escape(labels)}</p>'
              '<p class="note"><strong>Dictate in your normal Claude conversation:</strong> Talk me through this option. What works, what does not, and what would you like carried into the next design? You can refer to any named section.</p>'
              '<p class="meta">No form to fill in. This document does not record audio or send feedback. Your comments and approvals stay in the conversation.</p>'+''.join(companions)+'</div>')
        (out/f'{cid}.html').write_text(page(heading,body),encoding='utf-8')
    body=(f'<h1>{escape(plan["title"])}</h1><p class="note">Rough structure, not visual design. Compare grouping, hierarchy and customer task support.</p>'
          f'<p><strong>Same representative scenario:</strong> {escape(plan["scenario"])}</p>'
          '<p class="meta">Open one option at a time and dictate your review in Claude. Labels beside boxes are review annotations, not proposed customer-facing headings. No component selection or all-states controls.</p>'
          '<div class="grid">'+''.join(cards)+'</div>')
    (out/'index.html').write_text(page(plan['title'],body),encoding='utf-8')
    (out/'plan.json').write_text(json.dumps(plan,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return {'ok':True,'output':str(out.resolve()),'concepts':len(plan['concepts']),'files':len(list(out.iterdir())),
            'notice':'Static wire documents only. No app build, network actions, feedback collection or approval implied.'}

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',required=True,type=Path)
    parser.add_argument('--out',type=Path)
    parser.add_argument('--validate-only',action='store_true')
    args=parser.parse_args()
    try:
        plan=read_plan(args.plan)
        if args.validate_only:
            result={'ok':True,'concepts':len(plan['concepts']),'kind':plan['kind'],'limits':'Checks structure, not actual UX quality, state relevance or fidelity of requirement coverage.'}
        else:
            require(args.out is not None,'Provide --out, or use --validate-only.')
            result=render(plan,args.out)
        print(json.dumps(result,indent=2)); return 0
    except (WireError,OSError,ValueError,TypeError) as exc:
        print(json.dumps({'ok':False,'error':str(exc)}),file=sys.stderr); return 2

if __name__=='__main__':
    raise SystemExit(main())
