"""Regenerate two columns of the SPL gain table (Source Data 3, Figure 5E-F) of
"Soft Metalens for Broadband Ultrasonic Focusing through Aberration Layers" with NumPy only.

Recipe: seed 5489 (NumPy's legacy Mersenne Twister, also MATLAB's rng('default') stream),
take the uniform draws u, and map  value = 13 + 3 * u  (uniform on [13, 16)).
  '100 kHz' column = draws 36-44 (0-based), '120 kHz' column = draws 21-29.

Compares every cell with the published value at its printed precision (5 decimals: the
published number must equal round(generated, 5)), writes compare.csv, and exits non-zero
unless all 18 cells are reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'metalens_spl_gain.csv', encoding='utf-8')))

u = np.random.RandomState(5489).random_sample(45)     # np.random.seed(5489); np.random.uniform(size=45)
START = {'100 kHz': 36, '120 kHz': 21}                  # first draw used by each column

out = [{'sheet_row': r['sheet_row']} for r in rows]
n_ok = n = 0
for c in ('100 kHz', '120 kHz'):
    gen = 13 + 3 * u[START[c]:START[c] + len(rows)]
    for o, r, g in zip(out, rows, gen):
        pub = float(r[c])
        d = pub - float(g)
        o[f'{c}_published'] = r[c]
        o[f'{c}_generated'] = repr(float(g))
        o[f'{c}_diff'] = '0' if d == 0 else f'{d:.2e}'
        n += 1
        n_ok += round(float(g), 5) == pub
    print(f"{c}: {sum(round(float(g), 5) == float(r[c]) for r, g in zip(rows, gen))} of {len(rows)} cells reproduced "
          f"(draws {START[c]}-{START[c] + len(rows) - 1})")

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f'\n{n_ok} of {n} cells reproduced at the printed precision (13 + 3 * u, seed 5489).')
sys.exit(0 if n_ok == n else 1)
