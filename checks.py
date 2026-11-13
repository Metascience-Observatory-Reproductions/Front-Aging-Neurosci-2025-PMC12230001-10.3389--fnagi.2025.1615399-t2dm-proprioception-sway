"""Consistency checks on PMC12230001 that need no random-number generator.

Compares Table_1.xlsx (table_1.csv) with the paper's Tables 2 and 3, and looks at the data's
precision and correlation structure.   Run:  python checks.py   (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
COLS = ["Ankle_Dorsiflexion_Error", "Ankle_Plantarflexion_Error", "Postural_Sway", "Sway_Velocity",
        "Sway_Area", "Mean_Sway_Velocity", "AP_Sway", "ML_Sway"]
# Table 2: (T2DM mean, sd), (Control mean, sd), mean difference, CI low, CI high, Cohen's d
T2 = [((5.03, 1.00), (3.10, 0.87), 1.93, 1.61, 2.26, 2.055),
      ((7.46, 1.18), (4.96, 1.26), 2.50, 2.08, 2.92, 2.034),
      ((178.67, 36.38), (141.63, 29.13), 37.04, 25.71, 48.37, 1.115),
      ((5.33, 1.14), (3.98, 1.08), 1.36, 0.98, 1.74, 1.214),
      ((342.82, 45.50), (280.06, 43.57), 62.76, 47.44, 78.07, 1.398),
      ((6.25, 1.00), (4.85, 1.03), 1.40, 1.05, 1.75, 1.372),
      ((2.89, 0.52), (1.91, 0.44), 0.98, 0.81, 1.15, 2.008),
      ((2.07, 0.52), (1.45, 0.41), 0.62, 0.46, 0.79, 1.324)]
# Table 3: Neuropathy (n=42) mean, No neuropathy (n=24) mean, printed mean difference
T3 = [(5.48, 4.72, -0.76), (7.98, 6.08, 0.90), (192.54, 162.35, 30.19), (5.68, 4.85, 0.83),
      (358.34, 318.22, 40.12), (6.58, 5.98, 0.60), (3.01, 2.74, 0.27), (2.21, 1.88, 0.33)]

rows = list(csv.DictReader(open(HERE / "table_1.csv", encoding="utf-8")))
D = {g: np.array([[float(r[c]) for c in COLS] for r in rows if r["Group"] == g]).T
     for g in ("Control", "T2DM")}          # shape (8, 66)
n = 66

print("1. Table 2 mean ± SD against the workbook's own means and SDs (66 rows per group)")
hit_m = hit_s = 0
for j, c in enumerate(COLS):
    for g, k in (("T2DM", 0), ("Control", 1)):
        pm, ps = T2[j][k]
        m, s = D[g][j].mean(), D[g][j].std(ddof=1)
        hit_m += round(m, 2) == pm
        hit_s += round(s, 2) == ps
        print(f"   {c:27s} {g:8s} table {pm:7.2f} ± {ps:5.2f}   workbook {m:7.2f} ± {s:5.2f}   "
              f"z(mean) {(m - pm) / (ps / np.sqrt(n)):+.2f}")
print(f"   workbook mean equal to the Table 2 mean at 2 decimals: {hit_m} of 16; "
      f"SD equal: {hit_s} of 16")

print("\n2. Table 2's mean difference, 95% CI and Cohen's d, from the printed means and SDs, "
      "then from the workbook")
ok_md = ok_ci = ok_d = 0
for j, c in enumerate(COLS):
    (m1, s1), (m0, s0), md, lo, hi, d = T2[j]
    sp = np.sqrt((s1 ** 2 + s0 ** 2) / 2)
    se = sp * np.sqrt(2 / n)
    t = stats.t.ppf(0.975, 2 * n - 2)
    diff = m1 - m0
    ok_md += abs(diff - md) <= 0.0101
    ok_ci += abs(diff - t * se - lo) <= 0.031 and abs(diff + t * se - hi) <= 0.031
    ok_d += abs(diff / sp - d) <= 0.03
    a, b = D["T2DM"][j], D["Control"][j]
    dd = a.mean() - b.mean()
    sp2 = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
    ci = t * sp2 * np.sqrt(2 / n)
    print(f"   {c:27s} table: diff {md:6.2f} ({lo:.2f} to {hi:.2f}) d {d:.3f} | "
          f"from table means/SDs: {diff:6.2f} ({diff - t * se:.2f} to {diff + t * se:.2f}) d {diff / sp:.3f} | "
          f"workbook: {dd:6.2f} ({dd - ci:.2f} to {dd + ci:.2f}) d {dd / sp2:.3f}")
print(f"   rows where the printed values follow from the printed means and SDs "
      f"(difference within 0.01, CI ends within 0.03, d within 0.03): "
      f"difference {ok_md} of 8, CI {ok_ci} of 8, d {ok_d} of 8")
dd_ok = sum(abs(D["T2DM"][j].mean() - D["Control"][j].mean() - T2[j][2]) <= 0.0101 for j in range(8))
print(f"   rows where the workbook's own mean difference equals the printed one (within 0.01): {dd_ok} of 8")

print("\n3. Table 3 (neuropathy n = 42, no neuropathy n = 24) against Table 2's T2DM mean and itself")
cons = 0
for j, c in enumerate(COLS):
    a, b, pd_ = T3[j]
    w = (a * 42 + b * 24) / 66
    cons += abs(w - T2[j][0][0]) <= 0.011
    print(f"   {c:27s} weighted mean of the subgroups {w:7.2f}  Table 2 T2DM mean {T2[j][0][0]:7.2f}  "
          f"printed difference {pd_:+.2f}  neuropathy minus no neuropathy {a - b:+.2f}")
print(f"   rows where the weighted subgroup mean equals the Table 2 T2DM mean (within 0.011): {cons} of 8")
print("   The workbook has no neuropathy column, so Table 3 cannot be compared with it.")

print("\n4. Correlations between the eight columns, within each group (n = 66)")
crit = stats.t.ppf(0.975, n - 2)
rcrit = crit / np.sqrt(n - 2 + crit ** 2)
for g in ("Control", "T2DM"):
    R = np.corrcoef(D[g])
    iu = np.triu_indices(8, 1)
    r = R[iu]
    print(f"   {g:8s}: 28 pairs, largest |r| {abs(r).max():.2f}, mean |r| {abs(r).mean():.2f}, "
          f"{int((abs(r) > rcrit).sum())} pairs with p < 0.05 (|r| > {rcrit:.3f}; about 1.4 expected by chance)")
    print(f"             dorsiflexion vs plantarflexion error r = {R[0, 1]:+.2f}; "
          f"sway velocity vs mean sway velocity r = {R[3, 5]:+.2f}; AP vs ML sway r = {R[6, 7]:+.2f}; "
          f"postural sway vs sway area r = {R[2, 4]:+.2f}")

print("\n5. Precision, range and outliers")
vals = [r[c] for r in rows for c in COLS]
sig = [len(v.replace('-', '').replace('.', '').lstrip('0').rstrip('0')) for v in vals]
two_dec = sum(round(float(v), 2) == float(v) for v in vals)
print(f"   {len(vals)} values; significant digits stored: min {min(sig)}, median {int(np.median(sig))}, "
      f"max {max(sig)}; values already at 2 decimals or fewer: {two_dec}")
print(f"   smallest value in each column (all positive: {all(float(v) > 0 for v in vals)}): "
      + ", ".join(f"{c} {min(D[g][j].min() for g in D):.3f}" for j, c in enumerate(COLS)))
out = 0
for g, k in (("T2DM", 0), ("Control", 1)):
    for j in range(8):
        m, s = T2[j][k]
        out += int((abs(D[g][j] - m) > 3 * s).sum())
print(f"   values more than 3 table-SDs from the Table 2 mean: {out} of {len(vals)} "
      f"(the Methods say no extreme outliers were retained)")
print("   rows 2-67 are 'Control' and rows 68-133 are 'T2DM'; there is no participant ID, age, sex, "
      "HbA1c or neuropathy column.")
