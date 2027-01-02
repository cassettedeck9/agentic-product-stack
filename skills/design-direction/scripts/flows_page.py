#!/usr/bin/env python3
"""Check a flows.md and make the page people compare. Standard library only.

Usage: python3 flows_page.py path/to/flows.md
"""
import html
import re
import sys
from pathlib import Path

NEEDED = ("What happens", "The catch", "It has to know")
e = html.escape

STYLE = """*{box-sizing:border-box}body{font-family:system-ui,sans-serif;margin:0;color:#111;background:#fff;line-height:1.45}
main{max-width:1180px;margin:auto;padding:32px 20px 60px}h1{margin:0 0 6px;font-size:30px;line-height:1.2}p{margin:0 0 8px}
.top{color:#444}.flows{display:grid;gap:44px 40px;margin-top:30px}@media(min-width:820px){.flows{grid-template-columns:repeat(var(--n),minmax(0,1fr))}}
.flow{border-top:3px solid #111;padding-top:14px;max-width:460px}h2{margin:0 0 4px;font-size:22px}
.chosen h2 span{background:#ffe14d;font-size:14px;padding:2px 8px;margin-left:8px;vertical-align:middle}
.screen{border:2px solid #111;border-radius:8px;padding:12px 14px}h3{margin:0 0 8px;padding-bottom:6px;border-bottom:1px solid #999;font-size:17px}
ul{list-style:none;margin:0;padding:0}li{padding:2px 0}li small{color:#555;font-size:14px}.arrow{text-align:center;padding:6px 0;font-size:14px}
.arrow b{display:block;font-size:22px;line-height:1}.or{text-align:center;padding:12px 0;font-size:14px;color:#555}.notes{margin-top:16px}.open{margin-top:40px}.open ul{list-style:disc;padding-left:20px}"""


def fields(text):
    return {k.strip(): v.strip() for k, v in re.findall(r"^- ([^:\n]+):[ \t]*(.*)$", text, re.M)}


def lines_of(text):
    """Each line on a screen, and the screen it leads to, if any."""
    found = []
    for part in text.split(";"):
        if part.strip():
            line, _, to = part.partition(">")
            found.append((line.strip(), to.strip()))
    return found


def read(text):
    """Return the title, the lines at the top, the flows in order and what's still open."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    top, *rest = re.split(r"^## ", text, flags=re.M)
    title = re.search(r"^# (.+)$", top, re.M)
    flows, still_open = [], []
    for block in rest:
        name, _, body = block.partition("\n")
        if name.strip() == "Still open":
            still_open = re.findall(r"^- (.+)$", body, re.M)
            continue
        got = fields(body)
        screens = [(k.partition(",")[2].strip(), lines_of(v)) for k, v in got.items() if re.match(r"Screen \d+,", k)]
        flows.append({"name": name.strip(), "screens": screens, **got})
    return title[1].strip() if title else "", fields(top), flows, still_open


def check(title, head, flows):
    """Return what has to be fixed, and what's worth another look."""
    fix, look = [], []
    if not title:
        fix.append("The file has no title")
    fix += [f"The top of the file has no {key}" for key in ("Begins", "Ends", "Status", "Chosen") if not head.get(key)]
    if not 2 <= len(flows) <= 3:
        fix.append(f"There are {len(flows)} flows. Compare two or three. With only one, skip this page")
    names = [f["name"] for f in flows]
    if len(set(names)) < len(names):
        fix.append("Two flows have the same name")
    chosen = head.get("Chosen", "")
    if chosen and chosen not in names + ["Not yet"]:
        fix.append(f'Chosen is "{chosen}". Use a flow\'s name, or "Not yet"')
    seen = {}
    for f in flows:
        fix += [f"{f['name']} has no {key}" for key in NEEDED if not f.get(key)]
        screens = [name for name, _ in f["screens"]]
        if not screens:
            fix.append(f"{f['name']} has no screens")
        if len(set(screens)) < len(screens):
            fix.append(f"{f['name']} has two screens with the same name")
        fix += [f"{f['name']}: {name} is empty" for name, rows in f["screens"] if not rows]
        led = {to for _, rows in f["screens"] for _, to in rows if to}
        fix += [f"{f['name']}: nothing is called {to}" for to in sorted(led - set(screens))]
        look += [f"{f['name']}: nothing leads to {name}" for name in screens[1:] if name not in led]
        if len(screens) > 5:
            look.append(f"{f['name']} has {len(screens)} screens. Is it getting too detailed?")
        what = frozenset(line.casefold() for _, rows in f["screens"] for line, _ in rows)
        if what in seen:
            look.append(f"{f['name']} and {seen[what]} have the same things on them. Is it one flow, arranged two ways?")
        seen[what] = f["name"]
    return fix, look


def draw(flow, chosen):
    parts = []
    screens = flow["screens"]
    for n, (name, rows) in enumerate(screens):
        if n:
            tap = next((line for line, to in screens[n - 1][1] if to == name), None)
            parts.append(f'<div class="arrow">{e(tap)}<b aria-hidden="true">↓</b></div>' if tap else '<div class="or">or</div>')
        items = "".join(f"<li>{e(line)}{f' <small>→ {e(to)}</small>' if to else ''}</li>" for line, to in rows)
        parts.append(f'<div class="screen"><h3>{e(name)}</h3><ul>{items}</ul></div>')
    mark = " chosen" if chosen else ""
    label = "<span>Chosen</span>" if chosen else ""
    bends = f'<p><strong>It would change:</strong> {e(flow["It would change"])}</p>' if flow.get("It would change") else ""
    return (f'<section class="flow{mark}"><h2>{e(flow["name"])}{label}</h2><p>{e(flow["What happens"])}</p>{"".join(parts)}'
            f'<div class="notes"><p><strong>The catch:</strong> {e(flow["The catch"])}</p>'
            f'<p><strong>It has to know:</strong> {e(flow["It has to know"])}</p>{bends}</div></section>')


def page(title, head, flows, still_open):
    body = "".join(draw(f, f["name"] == head["Chosen"]) for f in flows)
    unsettled = "".join(f"<li>{e(o)}</li>" for o in still_open)
    unsettled = f'<div class="open"><h2>Still open</h2><ul>{unsettled}</ul></div>' if unsettled else ""
    return (f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(title)}</title><style>{STYLE}</style></head><body><main><h1>{e(title)}</h1>'
            f'<p class="top">Each box is a screen. The lines are what people see or can do there.</p>'
            f'<p class="top"><strong>Begins:</strong> {e(head["Begins"])} <strong>Ends:</strong> {e(head["Ends"])}</p>'
            f'<div class="flows" style="--n:{len(flows)}">{body}</div>{unsettled}</main></body></html>\n')


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    source = Path(argv[1])
    if not source.is_file():
        print(f"There's no file at {source}")
        return 1
    title, head, flows, still_open = read(source.read_text(encoding="utf-8"))
    fix, look = check(title, head, flows)
    if fix:
        print("Fix these, then run it again:\n" + "\n".join(f"- {f}" for f in fix))
        return 1
    out = source.with_suffix(".html")
    out.write_text(page(title, head, flows, still_open), encoding="utf-8")
    print(f"Made {out}: {len(flows)} flows")
    if look:
        print("Worth another look:\n" + "\n".join(f"- {t}" for t in look))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
