#!/usr/bin/env python3
"""Look at many pictures at once, and crop the good ones. Needs Pillow.

  python3 pictures.py sheet out.png picture1.jpg picture2.jpg ...
      Puts up to 60 small, named pictures on one sheet.

  python3 pictures.py crop in.jpg out.jpg 0 0.2 1 0.95
      Keeps part of a picture: left, top, right and bottom, from 0 to 1.
"""
import sys
from pathlib import Path

LIMIT = 60


def box(width, height, parts):
    """Turn four fractions into pixels, or raise ValueError."""
    left, top, right, bottom = (float(part) for part in parts)
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError("Use left, top, right and bottom from 0 to 1, such as 0 0.2 1 0.95")
    return round(left * width), round(top * height), round(right * width), round(bottom * height)


def sheet(out, paths, columns=10, width=190, height=300):
    from PIL import Image, ImageDraw
    rows = -(-len(paths) // columns)
    page = Image.new("RGB", (min(len(paths), columns) * width, rows * height), "white")
    draw = ImageDraw.Draw(page)
    for number, path in enumerate(paths):
        x, y = number % columns * width, number // columns * height
        with Image.open(path) as picture:
            small = picture.convert("RGB")
        small.thumbnail((width - 10, height - 24))
        page.paste(small, (x, y + 18))
        draw.text((x + 2, y + 3), Path(path).stem[:28], fill="black")
    page.save(out)


def crop(source, out, parts, longest=1400):
    from PIL import Image
    with Image.open(source) as picture:
        part = picture.convert("RGB").crop(box(*picture.size, parts))
    part.thumbnail((longest, longest))
    part.save(out, quality=85)


def main(argv):
    try:
        if len(argv) >= 4 and argv[1] == "sheet":
            if len(argv) - 3 > LIMIT:
                print(f"That's more than {LIMIT} pictures. Make several sheets.")
                return 1
            sheet(argv[2], argv[3:])
        elif len(argv) == 8 and argv[1] == "crop":
            crop(argv[2], argv[3], argv[4:])
        else:
            print(__doc__.strip())
            return 2
    except ImportError:
        print("This needs Pillow. Ask before installing it, or use another tool to look and crop.")
        return 1
    except (OSError, ValueError) as problem:
        print(problem)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
