# Working on The Morning Press

- Keep the public examples fictional. Keep private inputs, preferences, photos, machine settings, secrets, output and logs out of Git. Inspect both staged filenames and content before publishing. Never copy a personal plot into the public fixtures.
- Preserve offline generation with the Python standard library. Tests and normal generation must never move hardware, contact a service or schedule a job.
- Use millimeters, A3 landscape, a 10 mm minimum margin for path coordinates and numbered Inkscape layers. Preserve centerline pen strokes. Avoid font dependencies, fills, bitmap tracing and hidden geometry.
- Run `python3 -m unittest -v` before committing. For intentional changes to the artwork, run `python3 press.py --proofs --out examples` and generate the fictional batch with `python3 press.py --date 2026-01-01 --out out/check` in a fresh directory. Copy only the first fictional edition into `examples/Harbor-A3.svg`. Inspect the result at page scale.
- Report physical test results separately from software checks. Hardware operation requires a person at the machine.
