"""Regenerate the numeric cells of Table_1.xlsx (the supplementary data file) of PMC12230001.

Paper: "Sensorimotor dysfunction and postural instability in older adults with type 2 diabetes
mellitus: the role of proprioception and neuropathy", Frontiers in Aging Neuroscience 2025,
https://doi.org/10.3389/fnagi.2025.1615399

The workbook has 132 rows: 66 'Control' rows (sheet rows 2-67), then 66 'T2DM' rows (rows 68-133),
and eight measurement columns. Each column is one np.random.normal(mean, sd, 66) block of the
legacy NumPy generator seeded with 42, where (mean, sd) are the "mean ± SD" values printed in the
paper's Table 2. The 16 blocks are consecutive: controls first (columns in sheet order), then T2DM.

Run:  python replay.py     (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 66
COLUMNS = ["Ankle_Dorsiflexion_Error", "Ankle_Plantarflexion_Error", "Postural_Sway",
           "Sway_Velocity", "Sway_Area", "Mean_Sway_Velocity", "AP_Sway", "ML_Sway"]
# (mean, sd) per column, exactly as printed in Table 2 ("Comparison of proprioception and
# postural stability between T2DM and healthy controls")
TABLE2 = {
    "Control": [(3.10, 0.87), (4.96, 1.26), (141.63, 29.13), (3.98, 1.08),
                (280.06, 43.57), (4.85, 1.03), (1.91, 0.44), (1.45, 0.41)],
    "T2DM":    [(5.03, 1.00), (7.46, 1.18), (178.67, 36.38), (5.33, 1.14),
                (342.82, 45.50), (6.25, 1.00), (2.89, 0.52), (2.07, 0.52)],
}

# --- the generating recipe: one seed, 16 blocks in order ----------------------------------
np.random.seed(42)
gen = {g: {} for g in TABLE2}
for group in ("Control", "T2DM"):                      # stream positions 0-527, then 528-1055
    for col, (mean, sd) in zip(COLUMNS, TABLE2[group]):
        gen[group][col] = np.random.normal(mean, sd, N)

# --- compare with the published workbook --------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table_1.csv", encoding="utf-8")))
assert len(rows) == 2 * N
out, ok_total, n_total, max_abs = [], 0, 0, 0.0
for group in ("Control", "T2DM"):
    grp = [r for r in rows if r["Group"] == group]
    assert len(grp) == N
    for i, r in enumerate(grp):
        rec = {"Sheet_Row": r["Sheet_Row"], "Group": group}
        for col in COLUMNS:
            pub, g = float(r[col]), float(gen[group][col][i])
            d = pub - g
            # the workbook stores 15-17 significant digits, so agree to ~1e-12, far below the
            # printed rounding of any value
            ok = abs(d) <= 1e-12 * max(1.0, abs(g))
            ok_total += ok
            n_total += 1
            max_abs = max(max_abs, abs(d))
            rec[f"{col}_published"] = repr(pub)
            rec[f"{col}_generated"] = repr(g)
            rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for group in ("Control", "T2DM"):
    print(f"{group}: 8 columns x {N} rows drawn from stream positions "
          f"{0 if group == 'Control' else 8 * N}-{8 * N - 1 if group == 'Control' else 16 * N - 1}")
print(f"largest |published - generated| = {max_abs:.2e}")
print(f"\n{ok_total} of {n_total} published cells reproduced (np.random.seed(42), normal(mean, sd, 66) per block).")
sys.exit(0 if ok_total == n_total else 1)
