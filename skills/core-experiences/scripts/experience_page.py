#!/usr/bin/env python3
"""Check core-experiences.md and make the page people look at. Standard library only.

Usage: python3 experience_page.py path/to/core-experiences.md
It also makes the page for first-sketch.md, which has no build order yet.
"""
import html
import re
import sys
from pathlib import Path

NEEDED = ("Kind", "Job", "Care", "Order", "Begins", "Ends", "Problem", "Covers", "Leads to")
BEST, SIMPLE = "Be the best at this", "Keep it simple"
WORDS = {"title", "text", "note", "button", "second", "link", "field", "card", "row", "check", "switch", "tab"}
BLOCKS = WORDS | {"picture", "tick", "keys", "line", "gap"}
e = html.escape


def fields(text):
    return [(k.strip(), v.strip()) for k, v in re.findall(r"^- ([^:\n]+):[ \t]*(.*)$", text, re.M)]


def names(value):
    return [] if value.lower().startswith("nothing") else [n.strip() for n in value.split(",") if n.strip()]


def lines(value):
    """Turn "title: Hello; button: Yes | second: No" into rows of blocks, each a kind and its words.
    Older files list kinds with commas and have no words."""
    rows = [r for r in value.split(";" if ":" in value else ",") if r.strip()]
    return [[(k.strip(), w.strip()) for k, _, w in (b.partition(":") for b in r.split(" | "))] for r in rows]


def sketch(head):
    return head.get("Status", "").lower().startswith("first sketch")


def read(text):
    """Return the title, the lines at the top, the experiences in order, what changed and what's still open."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    top, *rest = re.split(r"^## ", text, flags=re.M)
    parts = {s.split("\n", 1)[0].strip(): s.partition("\n")[2] for s in rest}
    title = re.search(r"^# (.+)$", top, re.M)
    experiences = []
    for block in re.split(r"^### ", parts.get("The experiences", ""), flags=re.M)[1:]:
        name, _, body = block.partition("\n")
        pairs = fields(body)
        screens = [(k.partition(",")[2].strip(), lines(v))
                   for k, v in pairs if re.match(r"Screen \d+,", k)]
        experiences.append({"name": name.strip(), "screens": screens, **dict(pairs)})
    changed, still_open = (re.findall(r"^- (.+)$", parts.get(p, ""), re.M) for p in ("Since the first sketch", "Still open"))
    return title[1].strip() if title else "", dict(fields(top)), experiences, changed, still_open


def check(title, head, experiences):
    """Return what has to be fixed, and what's worth talking through."""
    fix, talk, known = [], [], [x["name"] for x in experiences]
    blank = []
    needed = [key for key in NEEDED if key != "Order" or not sketch(head)]
    if not title:
        fix.append("The file has no title")
    fix += [f"The top of the file has no {key}" for key in ("Promise", "Status", "Screens") if not head.get(key)]
    if head.get("Screens", "Phone") not in ("Phone", "Computer"):
        fix.append("Screens has to be Phone or Computer")
    if not experiences:
        fix.append('There are no experiences under "## The experiences"')
    fix += [f"Two experiences are called {n}" for n in sorted({n for n in known if known.count(n) > 1})]
    for x in experiences:
        fix += [f"{x['name']} has no {key}" for key in needed if not x.get(key)]
        if x.get("Care", BEST) not in (BEST, SIMPLE):
            fix.append(f'{x["name"]}: Care has to be "{BEST}" or "{SIMPLE}"')
        if not x["screens"]:
            fix.append(f"{x['name']} has no screens")
        for screen, rows in x["screens"]:
            blocks = [b for row in rows for b in row]
            fix += [f'{x["name"]}, {screen}: "{kind}" isn\'t a block' for kind, _ in blocks if kind not in BLOCKS]
            if any(words for _, words in blocks):
                fix += [f"{x['name']}, {screen}: {kind} has no words" for kind, words in blocks if kind in WORDS and not words]
            else:
                blank.append(f"{x['name']}, {screen}")
        fix += [f"{x['name']} leads to {n}, which isn't on the page" for n in names(x.get("Leads to", ""))
                if n not in known]
        if len(x["screens"]) > 5:
            talk.append(f"{x['name']} has {len(x['screens'])} screens. Is it more than one experience, or too much detail?")
    orders = sorted(x.get("Order", "") for x in experiences)
    if experiences and not sketch(head) and orders != sorted(str(n + 1) for n in range(len(experiences))):
        fix.append("Order has to number every experience once, starting at 1")
    if blank:
        which = "None of the screens have words yet" if len(blank) == sum(len(x["screens"]) for x in experiences) else f"No words yet: {'; '.join(blank)}"
        talk.append(f"{which}. Write what each one says.")
    best = sum(x.get("Care") == BEST for x in experiences)
    if experiences and not best:
        talk.append("Nothing is marked to be the best at.")
    if best > 3:
        talk.append(f"{best} experiences are marked to be the best at. Which three matter most?")
    one_way = []
    for x in experiences[1:]:
        ways = [o["name"] for o in experiences if o is not x and x["name"] in names(o.get("Leads to", ""))]
        if not ways:
            talk.append(f"Nothing leads to {x['name']}. How do people get there?")
        elif len(ways) == 1 and len(experiences) > 2:
            one_way.append(f"{x['name']} (from {ways[0]})")
    if one_way:
        talk.append(f"Only one way in: {', '.join(one_way)}. Does each need another, or belong inside the one before it?")
    if len(experiences) > 9:
        talk.append(f"There are {len(experiences)} experiences. Could any be joined?")
    return fix, talk


def drawn(x):
    out = ""
    for name, rows in x["screens"]:
        other = name.startswith("or ")
        shapes = ""
        for row in rows:
            bits = "".join(f'<i class="{kind}{"" if words or kind not in WORDS else " blank"}">{e(words)}</i>' for kind, words in row)
            shapes += f'<div class="side">{bits}</div>' if len(row) > 1 else bits
        out += (f'<figure{" class=other" if other else ""}><div class="screen">{shapes}</div>'
                f"<figcaption>{e(name[3:] if other else name)}</figcaption></figure>")
    return f'<div class="screens">{out}<p class="leads">Leads to {e(x["Leads to"])}</p></div>'


def page(title, head, experiences, changed, still_open):
    row, panels, first = "", "", sketch(head)
    for i, x in enumerate(experiences):
        best, story = x["Care"] == BEST, x.get("Story map", "")
        row += (f'<div class="exp"><button data-i="{i}" aria-pressed="false"{" class=best" if best else ""}>'
                f'<small>{e(x["Kind"])}</small><b>{e(x["name"])}</b><span>{e(x["Job"])}</span>'
                f'<small class="order">{e(" · ".join(([] if first else ["Build " + x["Order"]]) + (["story mapped"] if story else [])))}</small>'
                f'</button>{drawn(x)}</div>')
        facts = [("Begins", x["Begins"]), ("Ends", x["Ends"]), ("Problem it helps with" if first else "Roadmap problem", x["Problem"]),
                 ("Covers", x["Covers"]), ("How good", x["Care"])]
        facts += [(k, x[k]) for k in ("Today", "Why it stays separate") if x.get(k)]
        rows = "".join(f"<dt>{k}</dt><dd>{e(v)}</dd>" for k, v in facts)
        # Only a path inside the project can be a link, so a line in the file can't run code or leave it.
        if re.fullmatch(r"[\w./-]+\.html", story) and not story.startswith("/"):
            rows += f'<dt>Story map</dt><dd><a href="{e(story)}">See it step by step</a></dd>'
        panels += f'<section data-i="{i}"><a class="back" href="#top">Back to the top</a><h2>{e(x["name"])}</h2><dl>{rows}</dl></section>'
    news = "".join(f"<li>{e(c)}</li>" for c in changed)
    news = f'<div class="open"><h2>Since the first sketch</h2><ul>{news}</ul></div>' if news else ""
    note = ("This is a first sketch, drawn from the strategy alone, and some of it will be wrong. " if first else "") + (
        "It shows what each screen is for, not how it will look. The words are a first guess.")
    unsettled = "".join(f"<li>{e(o)}</li>" for o in still_open) or "<li>Nothing</li>"
    values = {"TITLE": e(title), "PROMISE": e(head["Promise"]), "STATUS": e(head["Status"]), "COUNT": str(len(experiences)),
              "SHAPE": head["Screens"].lower(), "ROW": row, "PANELS": panels, "NOTE": note, "CHANGED": news, "OPEN": unsettled}
    template = Path(__file__).with_name("experience_page.html").read_text(encoding="utf-8")
    return re.sub(r"__([A-Z]+)__", lambda m: values[m[1]], template)


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    source = Path(argv[1])
    if not source.is_file():
        print(f"There's no file at {source}")
        return 1
    title, head, experiences, changed, still_open = read(source.read_text(encoding="utf-8"))
    fix, talk = check(title, head, experiences)
    if fix:
        print("Fix these, then run it again:\n" + "\n".join(f"- {f}" for f in fix))
        return 1
    out = source.with_suffix(".html")
    out.write_text(page(title, head, experiences, changed, still_open), encoding="utf-8")
    screens = sum(len(x["screens"]) for x in experiences)
    print(f"Made {out}: {len(experiences)} experiences, {screens} screens")
    if talk:
        print("Worth talking through:\n" + "\n".join(f"- {t}" for t in talk))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
