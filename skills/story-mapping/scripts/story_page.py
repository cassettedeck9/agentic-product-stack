#!/usr/bin/env python3
"""Check a story-map.md and make the page people look at. Standard library only.

Usage: python3 story_page.py path/to/story-map.md
"""
import html
import re
import sys
from pathlib import Path

ROWS = ("Steps", "First version", "When it goes wrong", "Later")
e = html.escape


def fields(text):
    return {k.strip(): v.strip() for k, v in re.findall(r"^- ([^:\n]+):[ \t]*(.*)$", text, re.M)}


def read(text):
    """Return the title, the lines at the top, the moments in order and what's still open."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    top, *rest = re.split(r"^## ", text, flags=re.M)
    parts = {s.split("\n", 1)[0].strip(): s.partition("\n")[2] for s in rest}
    title = re.search(r"^# (.+)$", top, re.M)
    moments = []
    for block in re.split(r"^### ", parts.get("The story", ""), flags=re.M)[1:]:
        name, _, body = block.partition("\n")
        moments.append({"name": name.strip(), **fields(body)})
    still_open = re.findall(r"^- (.+)$", parts.get("Still open", ""), re.M)
    return title[1].strip() if title else "", fields(top), moments, still_open


def steps(moment):
    """Each step, and whether it's one that matters most."""
    return [(s.strip().strip("*"), s.strip().startswith("**")) for s in moment.get("Steps", "").split(";") if s.strip()]


def check(title, head, moments):
    """Return what has to be fixed, and what's worth talking through."""
    fix, talk = [], []
    if not title:
        fix.append("The file has no title")
    fix += [f"The top of the file has no {key}" for key in ("Who", "Begins", "Ends", "Status") if not head.get(key)]
    if len(moments) < 2:
        fix.append('The story needs at least two moments under "## The story"')
    for m in moments:
        fix += [f"{m['name']} has no {row}" for row in ROWS if not m.get(row)]
        if re.match(r"(?i)(nothing|none|not yet|skip)\b", m.get("First version", "")):
            talk.append(f"The first version does nothing for {m['name']}. Can someone still get to the end?")
    key = sum(k for m in moments for _, k in steps(m))
    if moments and not key:
        talk.append("No step is marked as one that matters most.")
    if key > 3:
        talk.append(f"{key} steps are marked as mattering most. Which three do?")
    if len(moments) > 7:
        talk.append(f"There are {len(moments)} moments. Is this more than one experience?")
    return fix, talk


def page(title, head, moments, still_open):
    label = "".join(f"<i>{row}</i>" for row in ROWS)
    columns = f'<div class="col labels"><i></i>{label}</div>'
    for n, m in enumerate(moments, 1):
        listed = "".join(f'<li{" class=key" if key else ""}>{e(s)}</li>' for s, key in steps(m))
        cells = "".join(f"<p><small>{row}</small>{e(m[row])}</p>" for row in ROWS[1:])
        columns += f'<div class="col"><h2>{n}. {e(m["name"])}</h2><ol>{listed}</ol>{cells}</div>'
    facts = "".join(f"<dt>{k}</dt><dd>{e(head[k])}</dd>" for k in ("Who", "Begins", "Ends"))
    back = head.get("Core experiences", "")
    # Only a path inside the project can be a link, so a line in the file can't run code or leave it.
    link = f'<p class="back"><a href="{e(back)}">See the whole product</a></p>' if re.fullmatch(r"[\w./-]+\.html", back) and not back.startswith("/") else ""
    unsettled = "".join(f"<li>{e(o)}</li>" for o in still_open) or "<li>Nothing</li>"
    values = {"TITLE": e(title), "STATUS": e(head["Status"]), "COUNT": str(len(moments)), "BACK": link,
              "FACTS": facts, "MAP": columns, "OPEN": unsettled}
    template = Path(__file__).with_name("story_page.html").read_text(encoding="utf-8")
    return re.sub(r"__([A-Z]+)__", lambda m: values[m[1]], template)


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    source = Path(argv[1])
    if not source.is_file():
        print(f"There's no file at {source}")
        return 1
    title, head, moments, still_open = read(source.read_text(encoding="utf-8"))
    fix, talk = check(title, head, moments)
    if fix:
        print("Fix these, then run it again:\n" + "\n".join(f"- {f}" for f in fix))
        return 1
    out = source.with_suffix(".html")
    out.write_text(page(title, head, moments, still_open), encoding="utf-8")
    print(f"Made {out}: {len(moments)} moments, {sum(len(steps(m)) for m in moments)} steps")
    if talk:
        print("Worth talking through:\n" + "\n".join(f"- {t}" for t in talk))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
