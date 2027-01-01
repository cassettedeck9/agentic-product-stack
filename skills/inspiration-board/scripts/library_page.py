#!/usr/bin/env python3
"""Check an inspiration library and write a page to browse it. Standard library only.

Usage: python3 library_page.py path/to/inspiration/library
"""
import json
import sys
from pathlib import Path

NEEDED = ("id", "img", "kind", "title", "why", "tags", "source")


def load(folder):
    """Return the entries and a list of problems in plain words."""
    entries, problems, seen = [], [], set()
    for number, line in enumerate((folder / "library.jsonl").read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            problems.append(f"Line {number} isn't valid JSON")
            continue
        if not isinstance(entry, dict):
            problems.append(f"Line {number} isn't one example in {{ }}")
            continue
        where = f"Line {number} ({entry.get('id', 'no id')})"
        problems += [f"{where} has no {key}" for key in NEEDED if not entry.get(key)]
        if entry.get("kind") not in ("pattern", "spark"):
            problems.append(f"{where} needs a kind: pattern or spark")
        if entry.get("kind") == "spark" and not entry.get("idea"):
            problems.append(f"{where} is a spark with no idea to try")
        if not isinstance(entry.get("tags", []), list):
            problems.append(f"{where} needs its tags in a list")
        if entry.get("url") and not str(entry["url"]).startswith(("https://", "http://")):
            problems.append(f"{where} has a link that isn't a web address")
        if entry.get("id") in seen:
            problems.append(f"{where} uses an id that's already taken")
        seen.add(entry.get("id"))
        name = str(entry.get("img", ""))
        if name and (Path(name).name != name or not (folder / "img" / name).is_file()):
            problems.append(f"{where} has no picture at img/{name}")
        entries.append(entry)
    return entries, problems


def page(entries):
    # "<" is escaped so that no text in the data can close the script tag.
    data = json.dumps(entries, ensure_ascii=False).replace("<", "\\u003c")
    return (Path(__file__).with_name("library_page.html").read_text(encoding="utf-8")).replace("__LIBRARY__", data)


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    folder = Path(argv[1])
    if not (folder / "library.jsonl").is_file():
        print(f"There's no library.jsonl in {folder}")
        return 1
    entries, problems = load(folder)
    if problems:
        print("\n".join(problems))
        print(f"\n{len(problems)} to fix. The page wasn't changed.")
        return 1
    (folder / "index.html").write_text(page(entries), encoding="utf-8")
    sparks = sum(entry["kind"] == "spark" for entry in entries)
    print(f"{len(entries) - sparks} patterns and {sparks} sparks. Open {folder / 'index.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
