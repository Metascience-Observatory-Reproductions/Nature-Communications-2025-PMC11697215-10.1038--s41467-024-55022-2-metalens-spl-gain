# Reproducing data in "Soft Metalens for Broadband Ultrasonic Focusing through Aberration Layers" with a random number generator

**Summary**

- Two of the six columns of the "SPL Gain (dB)" table in the paper's Source Data 3 (Figure 5E-F), '100 kHz' and '120 kHz' (rows 3-11, 18 cells), equal the output of NumPy's legacy generator seeded with 5489 (also MATLAB's default stream), mapped as `13 + 3 * u`, at the printed 5 decimals. `replay.py` reproduces 18 of 18 cells.
- The paper presents these gains as measured results ("the measured sound pressure levels with SML increase by ..."). It does not say any value was simulated or random.
- The other four columns ('200 kHz' to '500 kHz') are not reproduced by any generator. They are 20·log10 of simple ratios, and the figure's boxes for those four frequencies match them.
- The first two boxes of Fig. 5E, at 50 and 120 kHz, do not match the two generated columns: the printed whiskers reach 11.7 and 10.9 dB, below every value in those columns (13.1 dB at the lowest), and their means (13.4 and 13.2 dB) are not the columns' means (14.5 and 14.7 dB).

## Paper

Dong E., Zhang T., Zhang J., Su X., Qu S., Ye X., Gao Z., Gao C., Hui J., Wang Z., Fang N. X., Zhang Y. "Soft Metalens for Broadband Ultrasonic Focusing through Aberration Layers." *Nature Communications* 2025; 16: 308. [doi:10.1038/s41467-024-55022-2](https://doi.org/10.1038/s41467-024-55022-2) · [Europe PMC](https://europepmc.org/article/PMC/PMC11697215).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data file `41467_2024_55022_MOESM7_ESM.xlsx` is listed as "Source Data 3 - Figure 5E-F". Its single sheet holds two blocks:

- A2:G11, row label "SPL Gain (dB)": nine rows for each of six frequency columns ('100 kHz', '120 kHz', '200 kHz', '300 kHz', '400 kHz', '500 kHz'). The nine rows are unlabelled. `metalens_spl_gain.csv` transcribes it.
- H1:L122, "Position (mm)" from -60 to 60 and four profile columns, plotted in Fig. 5F. `fig5f_profiles.csv` transcribes it.

What the paper says about the gains (Results, "Experiments in ultrasound focusing through human skull phantom"):

> "Experimental statistical sound pressure level gain over 50 kHz to 0.4 MHz." (Fig. 5E caption)

> "the error bar based on the box and whisker plot shows the statistical sound pressure level at the center focus region, which is used to indicate SPL median between the upper and lower quartiles. Compared to the transducers without SML, the measured sound pressure levels with SML increase by 13.4 dB, 13.2 dB, 13.8 dB, 11.7 dB, 14.6 dB, and 14.8 dB at frequencies of 50 kHz, 120 kHz, 200 kHz, 300 kHz, 400 kHz, and 0.5 MHz, respectively."

The paper also uses finite element simulation ("Finite element simulation was employed to model the pressure acoustic scenario", Methods), but its Fig. 5E caption calls the gains experimental ("Experimental statistical sound pressure level gain"). Data availability: "All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials as well as Source Data. Source data are provided with this paper." The first column is labelled 100 kHz in the sheet and 50 kHz in the figure and text.

## Finding

```matlab
rng('default')                       % Mersenne Twister, seed 5489 (NumPy: np.random.seed(5489))
u = rand(45, 1);
spl_120kHz = 13 + 3 * u(22:30);      % sheet column '120 kHz', rows 3-11
spl_100kHz = 13 + 3 * u(37:45);      % sheet column '100 kHz', rows 3-11
```

- Each column is nine uniform draws on [13, 16), published to 5 decimals (trailing zeros dropped). The largest difference between published and generated is below 5 × 10⁻⁶, half a unit of the last printed digit.
- The two blocks come from the same stream, with the '120 kHz' block first (draws 21-29, 0-based) and the '100 kHz' block 15 draws later (draws 36-44).
- No derived column is involved: the values are the draws themselves, scaled. The paper does not say they were simulated or random.
- The '200 kHz' to '500 kHz' columns, and the position profiles, were screened against every indexed generator and seed (`screen/`) and not reproduced.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m`. The summary line is:

    18 of 18 cells reproduced at the printed precision (13 + 3 * u, seed 5489).

## Published vs generated values

All 9 rows of both columns (from `compare.csv`, generated value rounded to the printed 5 decimals):

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2">100 kHz</th><th colspan="2">120 kHz</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>15.08449</td><td>15.08449</td><td>13.10714</td><td>13.10714</td></tr>
<tr><td>4</td><td>13.9513</td><td>13.9513</td><td>15.54739</td><td>15.54739</td></tr>
<tr><td>5</td><td>15.85067</td><td>15.85067</td><td>15.80198</td><td>15.80198</td></tr>
<tr><td>6</td><td>13.10334</td><td>13.10334</td><td>15.03621</td><td>15.03621</td></tr>
<tr><td>7</td><td>14.31623</td><td>14.31623</td><td>15.27322</td><td>15.27322</td></tr>
<tr><td>8</td><td>14.14468</td><td>14.14468</td><td>15.2294</td><td>15.2294</td></tr>
<tr><td>9</td><td>15.29655</td><td>15.29655</td><td>14.17668</td><td>14.17668</td></tr>
<tr><td>10</td><td>15.3856</td><td>15.3856</td><td>14.96643</td><td>14.96643</td></tr>
<tr><td>11</td><td>13.56062</td><td>13.56062</td><td>13.51356</td><td>13.51356</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Text against columns.** The four non-generated columns have means 13.80, 11.68, 14.61 and 14.79 dB, which round to the 13.8, 11.7, 14.6 and 14.8 dB in the Results (the text calls them medians). The generated columns have means 14.52 and 14.74 dB; the text gives 13.4 dB (50 kHz) and 13.2 dB (120 kHz).
2. **Fig. 5E against the columns.** Reading the boxes in the PDF by eye (about 0.15 dB): the whiskers, mid-lines and means of the 200, 300, 400 and 500 kHz boxes agree with the minimum, maximum, median and mean of the corresponding columns to within 0.1 dB (for example 400 kHz, whiskers 11.2 and 17.5, mid-line 15.15, against 11.21, 17.50 and 15.14). The 50 and 120 kHz boxes do not: figure whiskers 11.7-15.7 and 10.9-16.6 and mid-lines 13.5 and 12.8, against column ranges 13.10-15.85 and 13.11-15.80 and medians 14.32 and 15.04. So the first two boxes are not plotted from these two columns.
3. **Ratio structure.** 7, 9, 9 and 9 of the 9 values in the four other columns equal 20·log10(a/b) for integers a ≤ 200, b ≤ 100 (for example 14/3, 28/5, 25/7, 20/3), to 5 decimals. This holds for 0 of 9 in each generated column and for 0.3% of random values on [13, 16).
4. **Repeated values.** The four other columns repeat values (7, 5, 7 and 8 distinct of 9); each generated column has 9 distinct values.
5. **The overall figure.** The Introduction and Discussion quote an improvement of 14.19 dB. The mean of all 54 sheet cells is 14.02 dB, the mean of the six gains in the text 13.58 dB and the mean of the four non-generated columns 13.72 dB.

## Not explained

- The 14.19 dB overall improvement is not matched by any simple average (observation 5).
- Which values the 50 and 120 kHz boxes of Fig. 5E were plotted from. They are not the two columns reproduced here.
- Draws 0-20 and 30-35 of the stream, and any draws after 44, are not found in the sheet. Why the '120 kHz' block comes before the '100 kHz' block is not known.
- The profile columns (H:L) are not reproduced by any generator. Two header pairs repeat ("SPL without SML(120 kHz)" twice, "SPL with SML(0.5 MHz)" twice) and Fig. 5F's legend says 400 kHz; this repository does not check how they map to the plotted curves.
- A match shows that the published numbers equal a generator's output. It does not show how they entered the file.

## Open checks

- The figure values in `checks.py` were read by eye from the article PDF; an exact check needs the figure's source file or higher-resolution art.
- The unlabelled nine rows could be repeated measurements, positions or trials; the paper does not say.
- Whether an earlier version of the work (thesis or preprint) has different values was not checked.

## Technical notes

- NumPy's `RandomState(5489).random_sample()` doubles equal MATLAB's `rand` after `rng('default')`, bit for bit. Octave needs the saved state in `mt19937_seed5489_state.txt` to do the same.
- The screen's own fit gave `13.0000015 + 3.0000004 * u` and `13.0000020 + 2.9999983 * u`; the round constants 13 and 3 reproduce every printed value. Draw indices here are 0-based in Python and 1-based in MATLAB.
- Block starts 21 and 36 are 15 draws apart, and 21 is also 6 + 15. This is only an observation; no program is claimed.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, supplementary spreadsheet, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2024_55022_MOESM7_ESM.xlsx [Sheet1], column '100 kHz' | `np.random.seed(5489)`, then `13 + 3 * np.random.random_sample(45)` | `rng('default')`, then `13 + 3 * rand(45, 1)` | 36–44 | 9 of 9 |
| F1B2 | 41467_2024_55022_MOESM7_ESM.xlsx [Sheet1], column '120 kHz' | `np.random.seed(5489)`, then `13 + 3 * np.random.random_sample(30)` | `rng('default')`, then `13 + 3 * rand(30, 1)` | 21–29 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `metalens_spl_gain.csv` | the SPL gain table (A2:G11) transcribed from the Source Data sheet |
| `fig5f_profiles.csv` | the position profiles (H1:L122), not reproduced |
| `transcribe.py` | writes both CSV files from the xlsx in `sources/` (needs openpyxl) |
| `replay.py` | regenerates the two columns with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `checks.py` | statistics, figure and ratio checks that need no generator |
| `compare.csv` | published, generated and diff for the 18 cells |
| `screen/` | saved `rngdetect screen` output for the two CSV files |
| `requirements.txt`, `.gitignore` | `numpy`; `sources/` is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by the National Key R&D program of China (Grant No. 2024YFD2401402, Y. Zhang), the Natural Science Foundation of Fujian Province of China (No.2022J02003, Y. Zhang), the Natural Science Foundation of China (Grant Nos: 62231011,12411530074, Y. Zhang), the National Natural Science Foundation of China (Grant No. 12074323, Y. Zhang), the Special Fund for Marine and Fishery Development of Xiamen (Grant No.20CZB015HJ01, Y. Zhang), the Water Conservancy Science and Technology Innovation Project of Guangdong (Grant No. 2020-16, Y. Zhang), the Major Science and Technology Project of Fujian (Grant No. 2021NZ033016, Y. Zhang). E. Dong want to thank Xiaohui Xu, Zhen Xiao and all Marine Bioinspired Acoustic Technology (MBAT) Lab members in Xiamen University for their helpful assistance in experiments. This work was supported by the Jockey Club Trust (Grant number GSP181, N. Fang) STEM Lab of Scalable and Sustainable Photonic Manufacturing in the University of Hong Kong. E. Dong, S. Qu, and N. Fang want to thank for startup funding from Materials Innovation Institute for Life Sciences and Energy (MILES), HKU-SIRI in Shenzhen to support this manuscript."
