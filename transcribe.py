"""Transcribe the published spreadsheet (sources/41467_2024_55022_MOESM7_ESM.xlsx, Source Data 3,
Figure 5E-F) into two CSV files with the sheet's own labels. Needs openpyxl. The xlsx is the
paper's open-access supplementary file and is kept locally in sources/ (gitignored)."""
import csv
from pathlib import Path
import openpyxl

HERE = Path(__file__).resolve().parent
ws = openpyxl.load_workbook(HERE / 'sources' / '41467_2024_55022_MOESM7_ESM.xlsx').active

# A2:G11 -> SPL gain table. Row 3 holds the label 'SPL Gain (dB)'; rows 3-11 are nine unlabelled rows.
with open(HERE / 'metalens_spl_gain.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['sheet_row'] + [ws.cell(2, c).value for c in range(2, 8)])   # B2:G2 = '100 kHz' ... '500 kHz'
    for r in range(3, 12):
        w.writerow([r] + [repr(ws.cell(r, c).value) if isinstance(ws.cell(r, c).value, float) else ws.cell(r, c).value for c in range(2, 8)])

# H1:L122 -> position profiles. The sheet repeats the headers of columns J and L as given.
with open(HERE / 'fig5f_profiles.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['sheet_row'] + [ws.cell(1, c).value for c in range(8, 13)])
    for r in range(2, 123):
        w.writerow([r] + [ws.cell(r, c).value for c in range(8, 13)])
