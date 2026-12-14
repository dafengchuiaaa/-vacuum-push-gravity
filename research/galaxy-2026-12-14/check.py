"""Recompute the reported statistics from the accompanying CSVs, Python 3.10+."""
import csv
from math import isclose, sqrt
from pathlib import Path


def rows(stem, **select):
    path = Path(__file__).with_name(stem + ".csv")
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.DictReader(f)
                if all(r[k] == str(v) for k, v in select.items())]


for r in rows("静止初态与预存空间晕", N=8192, steps=80):
    norm = sqrt(sum(float(r[k])**2 for k in ("jx", "jy", "jz")))
    assert isclose(norm, float(r["j_kpc_kms"]), rel_tol=1e-8)
    print(r["case"], r["cohort_radial_kms"], norm)

for n in (8192, 32768, 65536):
    shells = sorted(rows("静止星云分层起动", particles=n, case="moving"),
                    key=lambda r: int(r["shell"]))
    assert len(shells) == 4 and sum(int(r["count"]) for r in shells) == n
    fractions = [float(shells[-1][k])/float(shells[0][k])
                 for k in ("mean_ar_kms_per_Myr", "mean_ar_over_r_Myr_inverse_squared")]
    print("inward", n, sum(int(r["inward_count"]) for r in shells), *fractions)

run = rows("提前演化外圈读数", steps=320, case="catalog")
start, end = run[0], run[-1]
n0 = int(start["window_N"])
kept = int(end["initial_in_window"])
assert kept + int(end["initial_inside15"]) == n0
print("ring", n0, kept, kept/n0, int(end["window_N"])-kept)
for r in rows("空间超额分时运动响应", steps=320):
    if float(r["r_min_kpc"]) == 0:
        print("central response", r["start_Myr"], r["d_mean_vR_kms_per_fraction"])

views = rows("暗晕三轴投影", nine=1)
assert len(views) == 51
for r in views:
    for k in ("X", "baryon"):
        assert isclose(float(r["near_"+k])+float(r["outside_"+k]), float(r["full_"+k]),
                       rel_tol=1e-10, abs_tol=1e-5)
print("positive near/full", *(sum(float(r[k]) > 0 for r in views)
                              for k in ("near_X", "full_X")))
print("outside dominates", sum(abs(float(r["outside_X"])) > abs(float(r["near_X"])) for r in views))

for r in rows("径向距离与区间加速度"):
    assert isclose(1-2*float(r["q_log_mean"]), float(r["GU_log_slope"]), abs_tol=1e-12)
for r in rows("GW170817距离比核查"):
    d = float(r["GW_Mpc"])/float(r["EM_Mpc"])
    margin = 1-1/((1+float(r["z_approx"]))*d*d)
    assert isclose(margin, float(r["Y0_minus_Y"]), abs_tol=1e-12)
    if r["case"] == "central":
        print(r["EM_method"], d, margin)
