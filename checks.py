"""Consistency checks on the SPL gain table (Source Data 3, Figure 5E-F) that need no generator.

1. Column statistics against the gains the Results text reports for Fig. 5E.
2. Fig. 5E as printed (values read by eye from the PDF) against the sheet's columns.
3. The values of '200 kHz'..'500 kHz' are 20*log10 of simple ratios; those of '100 kHz', '120 kHz' are not.
4. Repeated values per column.
5. Where the two generated blocks sit in the stream, and which stream positions the sheet does not use.
6. The overall figure in the Introduction and Discussion (14.19 dB) against simple averages of the sheet.

Run:  python checks.py      (numpy only)
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'metalens_spl_gain.csv', encoding='utf-8')))
COLS = ['100 kHz', '120 kHz', '200 kHz', '300 kHz', '400 kHz', '500 kHz']
X = {c: np.array([float(r[c]) for r in rows]) for c in COLS}
GENERATED = ('100 kHz', '120 kHz')

# Results, "Transcranial ultrasound focusing applications": gains "at frequencies of 50 kHz, 120 kHz,
# 200 kHz, 300 kHz, 400 kHz, and 0.5 MHz": 13.4, 13.2, 13.8, 11.7, 14.6, 14.8 dB.
TEXT = dict(zip(COLS, [13.4, 13.2, 13.8, 11.7, 14.6, 14.8]))

print("1. Column statistics (9 values each) against the gains quoted in the Results (Fig. 5E)")
print("   The text names the first column's frequency 50 kHz; the sheet calls it '100 kHz'.")
print(f"   {'column':8s} {'mean':>7s} {'median':>7s} {'min':>7s} {'max':>7s}   text   mean rounds to text?")
for c in COLS:
    x = X[c]
    print(f"   {c:8s} {x.mean():7.3f} {np.median(x):7.3f} {x.min():7.3f} {x.max():7.3f}  {TEXT[c]:5.1f}   "
          f"{'yes' if round(x.mean(), 1) == TEXT[c] else 'NO'}{'   (generated column)' if c in GENERATED else ''}")
print("   The text says the gain is the median between the quartiles; the quoted numbers match the means.")

# Fig. 5E read by eye at 500 dpi from the article PDF (page 7), axis 0-24 dB; accuracy about +-0.15 dB.
FIG = {  # whisker low, whisker high, mid-line, mean marker
    '100 kHz': (11.72, 15.67, 13.46, 13.4),    # box labelled 50 kHz
    '120 kHz': (10.88, 16.63, 12.77, 13.17),
    '200 kHz': (12.04, 14.95, 13.98, 13.8),
    '300 kHz': (10.24, 13.15, 11.49, 11.67),
    '400 kHz': (11.20, 17.50, 15.15, 14.6),
    '500 kHz': (12.48, 17.64, 13.96, 14.8),
}
print("\n2. Fig. 5E as printed (read by eye, +-0.15 dB) against the sheet: lower whisker / upper whisker / mid-line / mean")
n_close = 0
for c in COLS:
    x = X[c]
    sheet = (x.min(), x.max(), np.median(x), x.mean())
    diff = [s - f for s, f in zip(sheet, FIG[c])]
    close = all(abs(d) <= 0.3 for d in diff)
    n_close += close
    print(f"   {c:8s} figure {FIG[c][0]:5.2f} {FIG[c][1]:5.2f} {FIG[c][2]:5.2f} {FIG[c][3]:5.2f} | sheet "
          f"{sheet[0]:5.2f} {sheet[1]:5.2f} {sheet[2]:5.2f} {sheet[3]:5.2f} | all within 0.3 dB: {'yes' if close else 'NO'}")
print(f"   {n_close} of 6 plotted boxes agree with the sheet column; the two that do not are the generated ones.")
print(f"   The sheet's generated columns lie entirely in [13, 16): min {min(X[c].min() for c in GENERATED):.2f}; "
      "the printed whiskers of the first two boxes reach 11.7 and 10.9 dB.")


def ratio_form(v, max_num=200, max_den=100):
    """Return (a, b) with a/b an integer ratio such that 20*log10(a/b) equals v at 5 decimals, else None."""
    r = 10 ** (v / 20)
    for b in range(1, max_den + 1):
        a = round(r * b)
        if 0 < a <= max_num and abs(20 * np.log10(a / b) - v) < 6e-6:
            return a, b
    return None


print("\n3. Is each value 20*log10(a/b) for integers a <= 200, b <= 100 (to the printed 5 decimals)?")
for c in COLS:
    f = [ratio_form(v) for v in X[c]]
    print(f"   {c:8s} {sum(t is not None for t in f)} of 9" + ('   ' + ' '.join(f'{a}/{b}' if (a, b) != (None, None) else '-' for a, b in
          [t or (None, None) for t in f]) if c not in GENERATED else ''))
rng = np.random.default_rng(0)
null = rng.uniform(13, 16, 20000).round(5)
print(f"   chance level, 20000 uniform values on [13, 16) rounded to 5 decimals: "
      f"{sum(ratio_form(v) is not None for v in null) / len(null):.4f} of values fit this form")

print("\n4. Repeated values within a column")
for c in COLS:
    print(f"   {c:8s} {len(set(X[c]))} distinct of 9")

print("\n5. Stream positions (0-based draw index of seed 5489; see replay.py)")
print("   '120 kHz' uses draws 21-29 and '100 kHz' draws 36-44: the blocks start 15 draws apart and the")
print("   '120 kHz' column comes earlier in the stream than the '100 kHz' column. Draws 0-20, 30-35 and 45 on")
print("   are not found in the sheet; no other column of the sheet matched any generator (screen/).")
print("\n6. The overall improvement quoted in the Introduction and Discussion: 14.19 dB")
print(f"   mean of the six sheet means: {np.mean([X[c].mean() for c in COLS]):.2f}")
print(f"   mean of the six gains in the text: {np.mean(list(TEXT.values())):.2f}")
print(f"   mean of all 54 cells: {np.concatenate([X[c] for c in COLS]).mean():.2f}")
print(f"   mean of the four non-generated columns: {np.mean([X[c].mean() for c in COLS if c not in GENERATED]):.2f}")
