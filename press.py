"""Turn short, locally supplied stories into one A3 pen plot per reader."""

import argparse
from datetime import date
import json
from pathlib import Path

from drawing import Drawing, width
from plates import PENS, first_light, pen_trial, skyline

EXAMPLES = Path(__file__).resolve().parent / "examples"


def wrap(text, height, available):
    lines = []
    for word in text.split():
        if width(word, height) > available:
            raise ValueError("A word is too wide for the column")
        if not lines or width(lines[-1] + " " + word, height) > available:
            lines.append(word)
        else:
            lines[-1] += " " + word
    return lines


def edition(record, day):
    if not isinstance(record, dict):
        raise ValueError("Every edition needs a JSON object")
    for key in ("reader", "headline", "story", "prompt"):
        value = record.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing text for {key}")
        width(value, 1)
    if width(record["reader"], 4.2) > 68:
        raise ValueError("Reader name too long for the masthead")
    if width(record["headline"], 10) > 375:
        raise ValueError("Headline too long")
    # Short stories can use larger lettering. Keep the last descenders
    # above the rule, even on a page with nine rows in each column.
    for size in (8.0, 7.2, 6.4, 5.6):
        if size > 5.6 and any(width(w, size) > 180 for w in record["story"].split()):
            continue
        story = wrap(record["story"], size, 180)
        if (len(story) - 1) // 2 * size * 1.7 <= 77:
            break
    question = wrap(record["prompt"], 5.5, 322)
    if len(story) > 18 or len(question) > 2:
        raise ValueError("Shorten the story or prompt to fit one page")

    page = Drawing(PENS, seed=day.toordinal())
    page.text("THE MORNING PRESS", 40, 14.5, tracking=1.15, slant=0)
    page.text(day.isoformat(), 35, 4.2, 18, slant=0)
    page.text(record["reader"], 35, 4.2, 335)
    page.line((17, 52), (403, 52))
    page.use(1)
    page.text("DAILY EDITION", 19, 3.7, tracking=1.25, slant=0)
    page.line((17, 50), (403, 50))
    skyline(page)
    page.use(0)
    page.text(record["headline"], 151, 10, slant=0.16)
    split = (len(story) + 1) // 2
    for i, line in enumerate(story):
        column, row = divmod(i, split)
        page.text(line, 171 + 1.7 * size * row, size, 21 + column * 195, slant=0.14)
    page.use(1)
    page.line((210, 163), (210, 244))
    page.line((17, 254), (403, 254))
    page.text("YOUR TURN", 271, 4.8, 21, tracking=1.15, slant=0)
    page.use(0)
    for i, line in enumerate(question):
        page.text(line, 271 + i * 9.5, 5.5, 75, slant=0.14)
    return page


def batch(source, output, day):
    readers = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(readers, list) or not readers:
        raise ValueError("Expected a nonempty JSON array of reader records")
    # Validate the entire run before creating a directory or writing a sheet.
    pages = [edition(reader, day) for reader in readers]
    folder = output / day.isoformat()
    folder.mkdir(parents=True, exist_ok=False)
    for number, page in enumerate(pages, 1):
        page.save(folder / f"edition-{number:02}.svg")
    return folder


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=EXAMPLES / "readers.json")
    parser.add_argument("--date", type=date.fromisoformat, default=date.today())
    parser.add_argument("--out", type=Path, default=Path("out"))
    parser.add_argument("--proofs", action="store_true", help="Generate calibration sheets only")
    args = parser.parse_args()
    if args.proofs:
        first_light().save(args.out / "First-Light-A3.svg")
        pen_trial().save(args.out / "Pen-Trial-A3.svg")
        print(args.out)
    else:
        print(batch(args.input, args.out, args.date))


if __name__ == "__main__":
    main()
