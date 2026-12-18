"""Offline regression checks for the shipped plates and the day batch."""

from datetime import date
import json
from pathlib import Path
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET

from drawing import Drawing, INK, SVG
from plates import PENS, first_light, pen_trial
from press import batch, edition, EXAMPLES

DAY = date(2026, 1, 1)
SOURCE = EXAMPLES / "readers.json"


class PressTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dest = Path(temp.name)
        self.reader = json.loads(SOURCE.read_text())[0]

    def check_art(self, file, count):
        root = ET.parse(file).getroot()
        self.assertEqual(root.tag, f"{{{SVG}}}svg")
        self.assertEqual(root.get("viewBox"), "0 0 420 297")
        self.assertEqual((root.get("width"), root.get("height")), ("420mm", "297mm"))
        self.assertEqual(len(root), count)
        for i, layer in enumerate(root, 1):
            self.assertEqual(layer.tag, f"{{{SVG}}}g")
            self.assertEqual(layer.get(f"{{{INK}}}groupmode"), "layer")
            self.assertTrue(layer.get(f"{{{INK}}}label").startswith(f"{i} "))
            self.assertEqual(layer.get("fill"), "none")
            self.assertGreater(len(layer), 0)
            for path in layer:
                self.assertEqual(path.tag, f"{{{SVG}}}path")
                data = path.get("d")
                self.assertRegex(data, r"^M[0-9.LQ ]+$")
                coords = [float(x) for x in re.findall(r"[0-9.]+", data)]
                self.assertEqual(len(coords) % 2, 0)
                self.assertTrue(all(10 <= x <= 410 for x in coords[::2]))
                self.assertTrue(all(10 <= y <= 287 for y in coords[1::2]))

    def test_five_distinct_pages_and_sample(self):
        folder = batch(SOURCE, self.dest, DAY)
        pages = sorted(folder.glob("*.svg"))
        self.assertEqual(len(pages), 5)
        self.assertEqual(len({p.read_bytes() for p in pages}), 5)
        self.assertEqual(pages[0].read_bytes(), (EXAMPLES / "Harbor-A3.svg").read_bytes())
        for page in pages:
            self.check_art(page, 2)

    def test_reproducible_calibration_sheets(self):
        for name, drawing, count in (("First-Light", first_light, 2), ("Pen-Trial", pen_trial, 6)):
            file = self.dest / (name + "-A3.svg")
            drawing().save(file)
            self.check_art(file, count)
            self.assertEqual(file.read_bytes(), (EXAMPLES / file.name).read_bytes())

    def test_invalid_second_reader_prevents_partial_batch(self):
        source = self.dest / "input.json"
        source.write_text(json.dumps([self.reader, dict(self.reader, story="Oops %")]))
        with self.assertRaisesRegex(ValueError, "Unsupported glyphs"):
            batch(source, self.dest, DAY)
        self.assertFalse((self.dest / DAY.isoformat()).exists())

    def test_preserve_previous_run(self):
        folder = batch(SOURCE, self.dest, DAY)
        (folder / "edition-01.svg").write_text("keep")
        with self.assertRaises(FileExistsError):
            batch(SOURCE, self.dest, DAY)
        self.assertEqual((folder / "edition-01.svg").read_text(), "keep")

    def test_reject_overflow_and_blank_fields(self):
        for field, value in (("reader", "W"*100), ("headline", "X"*200),
                             ("prompt", "tea "*500), ("story", "sea "*500),
                             ("story", " ")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                edition(dict(self.reader, **{field: value}), DAY)

    def test_margin_guard(self):
        with self.assertRaises(ValueError):
            Drawing(PENS).line((10, 10), (411, 10))


if __name__ == "__main__":
    unittest.main()
