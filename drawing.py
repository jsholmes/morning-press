"""Single-stroke lettering and numbered Inkscape pen layers. All units are mm."""

import math
import random
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = "http://www.w3.org/2000/svg"
INK = "http://www.inkscape.org/namespaces/inkscape"
ET.register_namespace("", SVG)
ET.register_namespace("inkscape", INK)


def read_font():
    # Two base-14 digits per point, with 'z' for -1. A q marks a control
    # point. A slash in the drawing instructions lifts the pen.
    digits = "z0123456789abcd"
    font = {" ": (5.75, [])}
    for line in Path(__file__).with_name("strokes.txt").read_text().splitlines():
        char, instructions = line.split(" ", 1)
        strokes = []
        for stroke in instructions.split("/"):
            points = []
            for token in stroke.split():
                x, y = (digits.index(c) - 1 for c in token[-2:])
                points.append((token.startswith("q"), x, y))
            strokes.append(points)
        advance = max(x for stroke in strokes for _, x, _ in stroke) + 2.55
        font[char] = advance, strokes
    return font


FONT = read_font()


def width(text, height, tracking=0):
    missing = set(text) - FONT.keys()
    if missing:
        raise ValueError(f"Unsupported glyphs: {sorted(missing)}")
    return sum(FONT[c][0] + tracking for c in text) * height * 0.77 / 9


class Drawing:
    """A3 landscape with a 10 mm protected margin on all four edges."""

    def __init__(self, pens, seed=16):
        self.random = random.Random(seed)
        self.root = ET.Element(f"{{{SVG}}}svg", width="420mm", height="297mm",
                               viewBox="0 0 420 297", style="background-color:#fffaf0")
        self.layers = []
        for number, (name, color, size) in enumerate(pens, 1):
            attrs = {
                "id": f"pen{number}", f"{{{INK}}}groupmode": "layer",
                f"{{{INK}}}label": f"{number} {name}", "fill": "none",
                "stroke": color, "stroke-width": str(size),
                "stroke-linecap": "round", "stroke-linejoin": "round",
            }
            self.layers.append(ET.SubElement(self.root, f"{{{SVG}}}g", attrs))
        self.use(0)

    def use(self, index):
        self.layer = self.layers[index]

    def path(self, points):
        commands = []
        control = False
        for i, (is_control, x, y) in enumerate(points):
            if not (10 <= x <= 410 and 10 <= y <= 287):
                raise ValueError(f"Stroke enters page margin at {x:.2f}, {y:.2f}")
            if is_control and (i == 0 or control):
                raise ValueError("Invalid quadratic control point")
            cmd = "M" if i == 0 else "Q" if is_control else " " if control else "L"
            commands.append(f"{cmd}{x:.2f} {y:.2f}")
            control = is_control
        if control or len(commands) < 2:
            raise ValueError("Incomplete stroke")
        ET.SubElement(self.layer, f"{{{SVG}}}path", d="".join(commands))

    def line(self, *points):
        self.path([(False, x, y) for x, y in points])

    def curve(self, point, steps=48):
        self.line(*(point(i / steps) for i in range(steps + 1)))

    def arc(self, x, y, rx, ry, start=0, end=math.tau, steps=48):
        def position(t):
            angle = start + (end - start) * t
            return x + rx * math.cos(angle), y + ry * math.sin(angle)
        self.curve(position, steps)

    def text(self, text, y, height=5, x=None, tracking=0, slant=0.09):
        """Write from a baseline with slight, repeatable glyph variation."""
        length = width(text, height, tracking)
        if x is None:
            x = 210 - length / 2
        unit = height / 9
        vary = self.random.uniform
        for char in text:
            advance, strokes = FONT[char]
            baseline = y + vary(-0.025, 0.025) * height
            tilt = slant + vary(-0.033, 0.033)
            sx = vary(0.96, 1.04) * unit * 0.77
            sy = vary(0.96, 1.04) * unit
            for stroke in strokes:
                self.path([(q, x + (u + (9-v)*tilt)*sx, baseline + (v-9)*sy)
                           for q, u, v in stroke])
            x += (advance + tracking) * unit * 0.77

    def save(self, output):
        output = Path(output)
        output.parent.mkdir(parents=True, exist_ok=True)
        ET.indent(self.root, space="  ")
        ET.ElementTree(self.root).write(output, encoding="utf-8", xml_declaration=True)
