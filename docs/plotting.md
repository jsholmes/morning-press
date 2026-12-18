# From SVG to paper

Start with the [six-pen trial](../examples/Pen-Trial-A3.svg), then run the [two-color proof](../examples/First-Light-A3.svg) before committing five sheets of good paper. These pages are designed for A3 landscape, 420 × 297 mm. US 11 × 17 paper has a different shape.

## 1. Pick a daily pen

Use one sheet of smooth, uncoated paper. Keep the stock and speed constant. Plot one numbered layer per pen. Layer 1 also draws the headings. The lettering in each test row follows identical paths translated down the page.

| Layer | Pen | What to check |
| --- | --- | --- |
| 1 | Sakura Pigma Micron 03 Black | Baseline for small writing and diagrams |
| 2 | Sakura Pigma Micron 01 Black | Does the thinnest line break on curves? |
| 3 | Sakura Pigma Micron 05 Black | Do the loops of small letters stay open? |
| 4 | Sakura Pigma Micron 05 Blue Black | Compare with black at the same width |
| 5 | Sakura Pigma Micron 05 Brown | Try a warm second ink for the sunrise |
| 6 | Platinum Preppy 03 Fine, blue-black ink | Check for directional skips and slow drying |

Start with light contact. For a fountain pen, check the nib orientation and ink flow on scrap first. Recheck the pen lift and landing after every change. Stop if the nib catches or drags.

The last three marks on each row are for a blot test. Once the head is clear, touch a clean scrap to a fresh mark at 5, 15 and 30 seconds respectively. Record the first clean interval, or longer than 30 seconds. Inspect the back for show-through. Judge readability at breakfast-table distance.

## 2. Check the plot

Install the [NextDraw command line tools](https://bantam.tools/nd_cli/) separately and follow the manufacturer's setup instructions. Secure the sheet, leave room for the arm and verify the home position. Use the original SVG at actual size. A screenshot or a browser printout loses the pen routes.

Simulate a layer first. These preview commands do not move the pen.

```sh
nextdraw examples/Pen-Trial-A3.svg --model 9 --mode layers --layer 1 --reordering 4 --preview
nextdraw examples/First-Light-A3.svg --model 9 --mode layers --layer 1 --reordering 4 --preview
nextdraw examples/First-Light-A3.svg --model 9 --mode layers --layer 2 --reordering 4 --preview
```

Model 9 selects the 1117. Reordering 4 preserves the drawing sequence and stroke direction. Check the preview for clipping. To run a physical pass with the machine prepared and attended, repeat just the chosen command without `--preview`. Change the layer number for the next pen and keep the sheet fixed.

On the two-ink proof, use the main pen for layer 1 and a warm accent for layer 2. Measure the 100 mm scale. The four crosses should sit in the centers of the circles. Check the tight spirals and the 0.5 mm lines for pooling or merging.

## 3. Run an edition

Substitute a generated edition file for the proof. For a single ink, use `--mode plot` and omit `--layer 1` to include both layers in one pass. For two inks, use the separate passes above. Let the ink dry before removing each page.

For five two-color sheets, try alternating the pass order between pages. Plot dark then warm on sheet one, warm then dark on sheet two, and so on. That takes five pen changes instead of nine. First confirm the two pass orders look equally good on the proof.

Keep a log under the ignored `runs/` folder. For each pen and paper combination record elapsed time, skips, smallest readable spacing, first clean blot and corner alignment. Time the sheet changes too. Those numbers will tell us how much of the morning a paper feeder could save.
