# Reproducing data in "Sensorimotor dysfunction and postural instability in older adults with type 2 diabetes mellitus: the role of proprioception and neuropathy" with a random number generator

**Summary**

- All **1,056 numeric cells** of the paper's supplementary data file `Table_1.xlsx` (8 measurement columns, 66 controls and 66 patients with type 2 diabetes) are reproduced exactly by NumPy's legacy generator with seed 42.
- The recipe is 16 consecutive `np.random.normal(mean, sd, 66)` blocks, where each `(mean, sd)` is a "mean ± SD" printed in the paper's Table 2. The blocks use one stream with no gaps: controls take draws 0-527, patients 528-1055.
- The paper presents the data as measurements from 132 participants. It does not say the values were simulated, and its Data Availability statement points to the Supplementary material.
- The workbook's own means and SDs do not equal Table 2's: 0 of 16 SDs and 1 of 16 means agree at two decimals. Table 2 holds the generator's parameters, not the dataset's statistics.

## Paper

Kardm S. M., Kardm A. S., Alanazi Z. A., Alnakhli H. H., Alkhamis B. A., Reddy R. S. "Sensorimotor
dysfunction and postural instability in older adults with type 2 diabetes mellitus: the role of
proprioception and neuropathy." *Frontiers in Aging Neuroscience* 2025; 17: 1615399, published 23 June 2025.
[doi:10.3389/fnagi.2025.1615399](https://doi.org/10.3389/fnagi.2025.1615399) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12230001).

## Dataset

The supplementary file `Table_1.xlsx` (not the paper's Table 1) has one sheet with 132 rows: 66 rows
labelled `Control` (sheet rows 2-67), then 66 labelled `T2DM` (rows 68-133). It has eight
measurement columns, `Ankle_Dorsiflexion_Error`, `Ankle_Plantarflexion_Error`, `Postural_Sway`,
`Sway_Velocity`, `Sway_Area`, `Mean_Sway_Velocity`, `AP_Sway` and `ML_Sway`, and no participant
ID, age, sex, HbA1c or neuropathy column. `table_1.csv` is the sheet transcribed.

What the paper says about these measurements:

- Abstract, Methods: "A cross-sectional study included 66 individuals with T2DM and 66 age- and sex-matched healthy controls." 
- Methods, Assessment of ankle proprioceptive function: "Each movement direction was tested three times, and the average proprioceptive error was calculated." Errors are in degrees from dual digital inclinometers.
- Methods, Assessment of postural balance measures: "Each participant performed three consecutive trials, with the mean values used for statistical analysis".
- Methods, Data analysis: "Descriptive statistics were reported as mean ± standard deviation (SD)."
- Data availability statement: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in this article/Supplementary material." The workbook is the article's only supplementary file.
- Table 2, "Comparison of proprioception and postural stability between T2DM and healthy controls", gives mean ± SD per group for the same eight variables.

The article does not mention simulation, random generation or a random seed anywhere.

## Finding

The 16 blocks are drawn in this order from a single seeded stream:

```python
np.random.seed(42)
for group in ("Control", "T2DM"):            # controls first, then patients
    for mean, sd in TABLE2[group]:           # the 8 variables, in column order
        column = np.random.normal(mean, sd, 66)
```

- **Parameters.** `(mean, sd)` are the Table 2 values as printed. For example, control dorsiflexion error is `normal(3.10, 0.87)`, patient postural sway is `normal(178.67, 36.38)`.
- **Stream positions.** Control columns take draws 0-527 (66 per column, in sheet order). Patient columns take draws 528-1055. There is no gap and no reordering inside this range.
- **Precision.** The values are not rounded. The workbook stores 13-16 significant digits, and every cell agrees with the generator's output to within 6e-14.
- **Derived columns.** None: all eight columns are direct draws.
- **Disclosure.** The paper does not say the values were simulated, random or synthetic.

Run `python replay.py` (NumPy only). It regenerates every cell, writes `compare.csv`, and exits non-zero on any mismatch:

    Control: 8 columns x 66 rows drawn from stream positions 0-527
    T2DM: 8 columns x 66 rows drawn from stream positions 528-1055
    largest |published - generated| = 5.68e-14

    1056 of 1056 published cells reproduced (np.random.seed(42), normal(mean, sd, 66) per block).

## Published vs generated values

First and last row of each group, to four decimals. `compare.csv` has all 132 rows with the exact
published and generated values and their differences.

<table>
<tr><th>Sheet row</th><th>Group</th><th></th><th>Ankle_Dorsiflexion_Error</th><th>Ankle_Plantarflexion_Error</th><th>Postural_Sway</th><th>Sway_Velocity</th><th>Sway_Area</th><th>Mean_Sway_Velocity</th><th>AP_Sway</th><th>ML_Sway</th></tr>
<tr><td>2</td><td>Control</td><td>published</td><td>3.5321</td><td>4.8693</td><td>110.6851</td><td>4.0429</td><td>269.0556</td><td>4.8374</td><td>1.1562</td><td>1.1631</td></tr>
<tr><td>2</td><td>Control</td><td>generated</td><td>3.5321</td><td>4.8693</td><td>110.6851</td><td>4.0429</td><td>269.0556</td><td>4.8374</td><td>1.1562</td><td>1.1631</td></tr>
<tr><td>67</td><td>Control</td><td>published</td><td>4.2799</td><td>5.0464</td><td>146.1080</td><td>2.8737</td><td>307.4370</td><td>4.3667</td><td>1.9255</td><td>1.4697</td></tr>
<tr><td>67</td><td>Control</td><td>generated</td><td>4.2799</td><td>5.0464</td><td>146.1080</td><td>2.8737</td><td>307.4370</td><td>4.3667</td><td>1.9255</td><td>1.4697</td></tr>
<tr><td>68</td><td>T2DM</td><td>published</td><td>5.2897</td><td>8.6843</td><td>157.8002</td><td>5.3510</td><td>355.1768</td><td>5.6978</td><td>3.5114</td><td>2.1784</td></tr>
<tr><td>68</td><td>T2DM</td><td>generated</td><td>5.2897</td><td>8.6843</td><td>157.8002</td><td>5.3510</td><td>355.1768</td><td>5.6978</td><td>3.5114</td><td>2.1784</td></tr>
<tr><td>133</td><td>T2DM</td><td>published</td><td>5.3637</td><td>7.2897</td><td>171.9767</td><td>5.5668</td><td>364.2694</td><td>5.5499</td><td>2.9040</td><td>1.7208</td></tr>
<tr><td>133</td><td>T2DM</td><td>generated</td><td>5.3637</td><td>7.2897</td><td>171.9767</td><td>5.5668</td><td>364.2694</td><td>5.5499</td><td>2.9040</td><td>1.7208</td></tr>
</table>


## Supporting observations (`python checks.py`)

1. **Table 2 reports the generator's parameters, not the dataset's statistics.**
   - The workbook's own mean equals the Table 2 mean at two decimals in 1 of 16 group-by-variable cells; its SD equals Table 2's in 0 of 16.
   - For example, control dorsiflexion error is 2.97 ± 0.79 in the workbook against 3.10 ± 0.87 in Table 2; patient mean sway velocity is 6.59 ± 0.89 against 6.25 ± 1.00.
2. **Table 2's differences, CIs and effect sizes follow from Table 2, not from the workbook.**
   - From the printed means and SDs, the mean difference is reproduced in 8 of 8 rows (within 0.01), Cohen's d in 8 of 8 (within 0.03) and the CI ends in 7 of 8 (within 0.03).
   - From the workbook, the mean difference equals the printed one in 0 of 8 rows. For example, mean sway velocity differs by 1.72 in the workbook and 1.40 in Table 2, and Cohen's d for ML sway is 1.71 against 1.324.
3. **Table 3 is inconsistent with Table 2.**
   - The weighted mean of the neuropathy (n = 42) and no-neuropathy (n = 24) means should equal the T2DM mean in Table 2. It does in 0 of 8 rows: for ankle plantarflexion error it is 7.29 against 7.46, for postural sway 181.56 against 178.67.
   - Printed mean differences have the wrong sign for dorsiflexion error (-0.76, with neuropathy higher) and are 0.90 for plantarflexion error where the printed means differ by 1.90.
   - The workbook has no neuropathy column, so Table 3 cannot be compared with the data.
4. **The columns are nearly uncorrelated.** Within each group, the 28 pairs of columns have a mean |r| of 0.10 and a largest |r| of 0.29 (3 pairs with p < 0.05 among controls, 1 among patients; about 1.4 are expected by chance). Sway velocity and mean sway velocity, for instance, have r = +0.05 (controls) and -0.04 (patients).
5. **No rounding.** All 1,056 values carry 13-16 significant digits and none is at two decimals or fewer, although each is described as a mean over three trials and every summary is printed to two decimals.
6. **Outliers.** 3 of 1,056 values lie more than 3 Table 2 SDs from the group mean. The Methods say values were screened at z = ±3 and "No extreme outliers were retained."

## Not explained

- **The paper's other numbers.** Table 1 (age, BMI, HbA1c and others), Table 4, the HbA1c correlations in Figure 3 and the neuropathy subgroups need data the workbook does not contain, so they were not tested.
- **How the workbook relates to the real study.** The Methods describe measurements on 132 participants. The workbook reproduces exactly from Table 2's printed summary values. Whether the workbook is a placeholder, a demonstration, a reconstruction from the summary statistics, or something else is not established.
- **Table 3's errors.** The sign and difference errors and the subgroup means that do not average to the Table 2 mean are not explained.
- Every numeric cell in the workbook is reproduced; nothing numeric is left unreproduced inside draws 0-1055. Whether the same program drew further values, for other tables, is unknown.

## Open checks

- Compare the workbook with the participants' source records, if the authors or the ethics committee hold them (REC# 245-2023).
- No earlier version of this work (thesis, preprint or conference paper) was found by one web search for the title.

## Technical notes

- `numpy_legacy:normal:even`: legacy normal draws come in pairs, and each block has even length (66), so consecutive `normal(mean, sd, 66)` calls equal slices of one standard-normal stream with `mean + sd * z`.
- The 417 cells whose published and generated doubles differ in the last bit or two (largest 5.7e-14, at values near 280) are the 15-17 digit storage of the xlsx file, not a different recipe. `replay.py` accepts a difference of at most 1e-12 times max(1, |value|).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Related reproductions

Shared authors are the same named people, with King Khalid University affiliations in each article's XML. No existing reproduction repo shares an author with this paper.

- Related flagged paper (no reproduction repo yet): Reddy et al. *PeerJ* 2024, [doi:10.7717/peerj.17630](https://doi.org/10.7717/peerj.17630); shared authors Reddy, Alkhamis, Alnakhli, same kind of match (seed 0).
- Related flagged paper (no reproduction repo yet): Reddy et al. *Frontiers in Public Health* 2024, [doi:10.3389/fpubh.2024.1415882](https://doi.org/10.3389/fpubh.2024.1415882); shared authors Reddy, Alkhamis, Alnakhli, same kind of match (seed 0).
- Related flagged paper (no reproduction repo yet): Alkhamis et al. *PLOS ONE* 2024, [doi:10.1371/journal.pone.0298625](https://doi.org/10.1371/journal.pone.0298625); shared authors Alkhamis, Reddy, same kind of match (seed 0).
- Related flagged paper (no reproduction repo yet): Alkhamis et al. *Journal of Orthopaedic Surgery and Research* 2025, [doi:10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y); shared authors Alkhamis, Reddy, same kind of match (seed 0).
- Related flagged paper (no reproduction repo yet): ALMohiza et al. *Journal of Orthopaedic Surgery and Research* 2025, [doi:10.1186/s13018-025-05683-6](https://doi.org/10.1186/s13018-025-05683-6); shared authors Reddy, same kind of match (seed 0).
- Related flagged paper (no reproduction repo yet): Alqahtani et al. *Journal of Orthopaedic Surgery and Research* 2025, [doi:10.1186/s13018-025-06054-x](https://doi.org/10.1186/s13018-025-06054-x); shared authors Kardm, Alnakhli, Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Anand et al. *PLOS One* 2025, [doi:10.1371/journal.pone.0323457](https://doi.org/10.1371/journal.pone.0323457); shared authors Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Kandakurti et al. *Frontiers in Bioengineering and Biotechnology* 2025, [doi:10.3389/fbioe.2025.1622679](https://doi.org/10.3389/fbioe.2025.1622679); shared authors Reddy, Alnakhli, Alkhamis, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Koura et al. *Frontiers in Medicine* 2026, [doi:10.3389/fmed.2026.1760680](https://doi.org/10.3389/fmed.2026.1760680); shared authors Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Reddy et al. *Frontiers in Neurology* 2025, [doi:10.3389/fneur.2025.1601778](https://doi.org/10.3389/fneur.2025.1601778); shared authors Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Alshahrani et al. *Frontiers in Public Health* 2025, [doi:10.3389/fpubh.2025.1497079](https://doi.org/10.3389/fpubh.2025.1497079); shared authors Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Alshahrani et al. *Frontiers in Aging Neuroscience* 2025, [doi:10.3389/fnagi.2025.1656854](https://doi.org/10.3389/fnagi.2025.1656854); shared authors Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Koura et al. *Frontiers in Pediatrics* 2025, [doi:10.3389/fped.2025.1595125](https://doi.org/10.3389/fped.2025.1595125); shared authors Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Alkhamis et al. *Frontiers in Psychiatry* 2025, [doi:10.3389/fpsyt.2025.1610894](https://doi.org/10.3389/fpsyt.2025.1610894); shared authors Alkhamis, Alnakhli, Kardm, Reddy, same kind of match (seed 42).
- Related flagged paper (no reproduction repo yet): Reddy et al. *PeerJ* 2025, [doi:10.7717/peerj.20372](https://doi.org/10.7717/peerj.20372); shared authors Reddy, Alnakhli, Alkhamis, same kind of match (seed 42).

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
| F1B1 | Table_1.xlsx [Sheet1], column 'Ankle_Dorsiflexion_Error' | `np.random.seed(42)`, then `np.random.normal(3.1, 0.87, 66)` | — | 0–65 | 66 of 66 |
| F1B2 | Table_1.xlsx [Sheet1], column 'Ankle_Dorsiflexion_Error' | `np.random.seed(42)`, then `np.random.normal(5.03, 1, 594)` | — | 528–593 | 66 of 66 |
| F1B3 | Table_1.xlsx [Sheet1], column 'Ankle_Plantarflexion_Error' | `np.random.seed(42)`, then `np.random.normal(4.96, 1.26, 132)` | — | 66–131 | 66 of 66 |
| F1B4 | Table_1.xlsx [Sheet1], column 'Ankle_Plantarflexion_Error' | `np.random.seed(42)`, then `np.random.normal(7.46, 1.18, 660)` | — | 594–659 | 66 of 66 |
| F1B5 | Table_1.xlsx [Sheet1], column 'Postural_Sway' | `np.random.seed(42)`, then `np.random.normal(141.63, 29.13, 198)` | — | 132–197 | 66 of 66 |
| F1B6 | Table_1.xlsx [Sheet1], column 'Postural_Sway' | `np.random.seed(42)`, then `np.random.normal(178.67, 36.38, 726)` | — | 660–725 | 66 of 66 |
| F1B7 | Table_1.xlsx [Sheet1], column 'Sway_Velocity' | `np.random.seed(42)`, then `np.random.normal(3.98, 1.08, 264)` | — | 198–263 | 66 of 66 |
| F1B8 | Table_1.xlsx [Sheet1], column 'Sway_Velocity' | `np.random.seed(42)`, then `np.random.normal(5.33, 1.14, 792)` | — | 726–791 | 66 of 66 |
| F1B9 | Table_1.xlsx [Sheet1], column 'Sway_Area' | `np.random.seed(42)`, then `np.random.normal(280.06, 43.57, 330)` | — | 264–329 | 66 of 66 |
| F1B10 | Table_1.xlsx [Sheet1], column 'Sway_Area' | `np.random.seed(42)`, then `np.random.normal(342.82, 45.5, 858)` | — | 792–857 | 66 of 66 |
| F1B11 | Table_1.xlsx [Sheet1], column 'Mean_Sway_Velocity' | `np.random.seed(42)`, then `np.random.normal(4.85, 1.03, 396)` | — | 330–395 | 66 of 66 |
| F1B12 | Table_1.xlsx [Sheet1], column 'Mean_Sway_Velocity' | `np.random.seed(42)`, then `np.random.normal(6.25, 1, 924)` | — | 858–923 | 66 of 66 |
| F1B13 | Table_1.xlsx [Sheet1], column 'AP_Sway' | `np.random.seed(42)`, then `np.random.normal(1.91, 0.44, 462)` | — | 396–461 | 66 of 66 |
| F1B14 | Table_1.xlsx [Sheet1], column 'AP_Sway' | `np.random.seed(42)`, then `np.random.normal(2.89, 0.52, 990)` | — | 924–989 | 66 of 66 |
| F1B15 | Table_1.xlsx [Sheet1], column 'ML_Sway' | `np.random.seed(42)`, then `np.random.normal(1.45, 0.41, 528)` | — | 462–527 | 66 of 66 |
| F1B16 | Table_1.xlsx [Sheet1], column 'ML_Sway' | `np.random.seed(42)`, then `np.random.normal(2.07, 0.52, 1056)` | — | 990–1055 | 66 of 66 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table_1.csv` | the supplementary `Table_1.xlsx` transcribed (sheet row, group and the eight columns) |
| `replay.py` | regenerates all 1,056 cells with NumPy, writes `compare.csv`, exits non-zero on a mismatch |
| `compare.csv` | published, generated and difference for every cell |
| `checks.py` | consistency checks against Tables 2 and 3, correlations and precision (needs `scipy`) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The authors declare that financial support was received for the research and/or publication of this article. The study was funded by the Deanship of Research and Graduate Studies, King Khalid University: grant number RGP. 2/22/46."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
