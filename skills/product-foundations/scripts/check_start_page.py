#!/usr/bin/env python3
"""Check a start page (INDEX.md) against its product's decisions and foundations.

Usage: python3 check_start_page.py docs/product-wiki/INDEX.md
Prints what to fix and exits with 1, or says it's in step and exits with 0. Changes nothing.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ID = re.compile(r"\b[A-Z]{2,}-[A-Z]*\d+\b")
LONG = 700


def section(text, heading):
    match = re.search(rf"^## {re.escape(heading)}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match[1] if match else ""


def rows(table):
    """Yield (ID, whole row) for each table row that starts with a decision number."""
    for line in table.splitlines():
        cells = [c.strip(" *`") for c in line.strip().strip("|").split("|")]
        if line.lstrip().startswith("|") and ID.fullmatch(cells[0]):
            yield cells[0], line


def product_folder(page):
    """The product this page is about, or None if it only lists several."""
    if (page.parent / "foundations.md").exists() or (page.parent / "decisions.md").exists():
        return page.parent
    found = [p for p in sorted(page.parent.glob("products/*")) if p.is_dir()]
    return found[0] if len(found) == 1 else None


def check(page):
    text = page.read_text(encoding="utf-8")
    problems = []
    for target in re.findall(r"\]\(<?([^)>\s]+)", text):
        path = unquote(target.split("#")[0])
        if path and not re.match(r"[a-z][a-z0-9+.-]*:", path, re.I) and not (page.parent / path).exists():
            problems.append(f"Broken link: {target}")
    words = len(re.sub(r"\]\([^)]*\)", "]", text).split())
    if words > LONG:
        problems.append(f"Too long: {words} words. Aim for about 500")

    product = product_folder(page)
    if not product:
        return problems
    on_page = set(ID.findall(text))
    as_rules = set(ID.findall(section(text, "Rules in force")))

    decisions = product / "decisions.md"
    if decisions.exists():
        log = decisions.read_text(encoding="utf-8")
        in_force, known = section(log, "In force"), set()
        for number, row in rows(in_force):
            known.add(number)
            if "APPROVED CHOICE" in row and number not in on_page:
                problems.append(f"{number} is approved but isn't on the page")
            elif "APPROVED CHOICE" not in row and number in as_rules:
                problems.append(f"{number} is shown as a rule but isn't approved")
        replaced = {number for number, _ in rows(section(log, "Replaced"))} - known
        problems += [f"{n} was replaced but is still on the page" for n in sorted(replaced & on_page)]
        problems += [f"{n} is shown as a rule but isn't in decisions.md" for n in sorted(as_rules - known - replaced)]

    foundations = product / "foundations.md"
    if foundations.exists():
        source = re.search(r"^status:\s*['\"]?(.*)", foundations.read_text(encoding="utf-8"), re.M)
        shown = re.search(r"^\*\*Status:\*\*\s*(.*)", text, re.M)
        if not shown:
            problems.append("The page doesn't say its status")
        elif source and source[1].upper().startswith("APPROVED") != shown[1].upper().startswith("APPROVED"):
            problems.append(f"The page's status is \"{shown[1]}\", but foundations.md says \"{source[1]}\"")
    return problems


def main():
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit(__doc__)
    problems = check(Path(sys.argv[1]))
    print("\n".join(problems) if problems else "The start page is in step.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
