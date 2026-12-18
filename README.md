# The Morning Press

Five readers, five different front pages, one pen at a time. A small offline typesetter for the **Bantam Tools NextDraw 1117**. Each A3 page pairs a harbor at sunrise with a short story and a question for the reader.

![Sample edition with a harbor sunrise, two columns of hand lettering and a writing prompt](examples/Harbor-A3.svg)

[Open the sample](examples/Harbor-A3.svg) · [Two-ink proof](examples/First-Light-A3.svg) · [Six-pen trial](examples/Pen-Trial-A3.svg) · [Plotting guide](docs/plotting.md)

## Make a morning run

Use Python 3.9 or later. The generator uses only the standard library. You can try it without a plotter.

```sh
git clone https://github.com/jsholmes/morning-press.git
cd morning-press
python3 -m unittest -v
python3 press.py --date 2026-01-01
```

Open `out/2026-01-01/edition-01.svg` in a browser. The five fictional readers in [readers.json](examples/readers.json) get one numbered file each, in input order. Omit the date for today. A second run for the same day needs a fresh destination such as `--out out/revision`.

## Write for your own readers

```sh
mkdir -p private
cp -n examples/readers.json private/readers.json
```

Edit the local copy. Give each reader a name, headline, story and prompt. For example, a one-reader file might look like this.

```json
[
  {
    "reader": "Pip",
    "headline": "Lost and found",
    "story": "A brass key turned up in the nest. The only lock in the garden belongs to the moon.",
    "prompt": "What will happen at dusk?"
  }
]
```

```sh
python3 press.py --input private/readers.json --out out/personal
```

Keep real reader data under `private/` and generated pages under `out/`. Both are ignored by Git. A page contains readable personal information even when every letter is drawn as a path.

## How the pen writes

- [strokes.txt](strokes.txt) describes the route of the nib through each glyph. Letters can have several strokes, like the stem and crossbar of a t. There are no outline fonts to trace.
- [drawing.py](drawing.py) varies slant, height and baseline slightly. The same inputs and date reproduce the same page. The alphabet covers A–Z, a–z, digits, spaces and `.,'?!-+/`. Use straight apostrophes.
- [press.py](press.py) wraps the story into two columns and adjusts the lettering size. It checks every reader for missing glyphs and overflow before writing the batch.
- [plates.py](plates.py) draws the skyline and calibration sheets. Run `python3 press.py --proofs` to regenerate both sheets under `out/`. Each numbered layer is a separate pass. Ink colors and line weights on screen are approximations.

## What comes next

The current version lays out supplied stories. A person operates the plotter, changes the pen and replaces each sheet. The next milestone is a timed five-page run on real paper. After that, a private service could select topics using reader feedback and prepare a morning queue. A future paper handler would need to verify sheet position and detect missed or double pickups before starting each plot.
