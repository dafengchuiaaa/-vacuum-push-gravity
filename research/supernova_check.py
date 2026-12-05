"""Independent single-supernova check for the bounded-K constant-G control.

The script selects the Pantheon+ object closest to the bounded-K density-peak
redshift among candidates with 0.35 < zHD < 0.65 and zHDERR < 0.01. It then
compares the bounded-K and flat-LambdaCDM luminosity-distance predictions.
The observed MU_SH0ES zero point is SH0ES-calibrated, so the absolute distance
modulus uses H0 = 73.04 km/s/Mpc. The Planck/BAO-fit value H0 = 67.69 is used
only to infer the control-shape Omega_m0 from the archived H(z) values.
Only the Python standard library is required.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path
import tempfile
import urllib.request


DATA_URL = (
    "https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/"
    "Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES.dat"
)
C_KM_S = 299792.458
H0_FIT = 67.69
H0_SH0ES = 73.04
N_K = 0.7269
Z_K = 0.4289
Z_REF = 0.4293
H_Z_REF_K = 86.90
H_Z_REF_LCDM = 86.04


def storage_ratio(z: float, n_k: float = N_K, z_k: float = Z_K) -> float:
    """Return epsilon_X(z) / epsilon_X(0) for the bounded-K curve."""
    x = -math.log1p(z)
    x_k = -math.log1p(z_k)
    return (
        math.cosh(n_k * x_k / 2.0)
        / math.cosh(n_k * (x - x_k) / 2.0)
    ) ** (6.0 / n_k)


def infer_omega_m(h0: float, h_z: float, z: float) -> float:
    """Infer flat-LambdaCDM Omega_m0 from H0 and one H(z) value."""
    e = h_z / h0
    a = 1.0 / (1.0 + z)
    return (e * e - 1.0) / (a ** -3 - 1.0)


def infer_bounded_omega_m(h0: float, h_z: float, z: float) -> float:
    """Infer flat bounded-K Omega_m0 from H0 and one H(z) value."""
    e = h_z / h0
    a = 1.0 / (1.0 + z)
    r = storage_ratio(z)
    return (e * e - r) / (a ** -3 - r)


def expansion_rate(z: float, omega_m: float, model: str) -> float:
    matter = omega_m * (1.0 + z) ** 3
    if model == "K":
        return math.sqrt(matter + (1.0 - omega_m) * storage_ratio(z))
    if model == "LCDM":
        return math.sqrt(matter + (1.0 - omega_m))
    raise ValueError(model)


def simpson(func, lower: float, upper: float, intervals: int = 10000) -> float:
    if intervals % 2:
        intervals += 1
    step = (upper - lower) / intervals
    total = func(lower) + func(upper)
    for index in range(1, intervals):
        weight = 4.0 if index % 2 else 2.0
        total += weight * func(lower + index * step)
    return total * step / 3.0


def distance_modulus(
    z_hd: float,
    z_hel: float,
    omega_m: float,
    model: str,
    h0: float = H0_SH0ES,
) -> tuple[float, float, float]:
    comoving = C_KM_S / h0 * simpson(
        lambda z: 1.0 / expansion_rate(z, omega_m, model), 0.0, z_hd
    )
    luminosity = (1.0 + z_hel) * comoving
    mu = 5.0 * math.log10(luminosity) + 25.0
    return comoving, luminosity, mu


def load_rows(path: Path | None) -> list[dict[str, float | str]]:
    if path is None:
        with tempfile.TemporaryDirectory() as directory:
            data_path = Path(directory) / "Pantheon+SH0ES.dat"
            urllib.request.urlretrieve(DATA_URL, data_path)
            return load_rows(data_path)

    rows: list[dict[str, float | str]] = []
    with path.open(encoding="utf-8") as handle:
        header = handle.readline().split()
        for line in handle:
            if not line.strip():
                continue
            fields = line.split()
            row = dict(zip(header, fields))
            rows.append(row)
    return rows


def select_supernova(rows: list[dict[str, float | str]]) -> dict[str, float | str]:
    candidates = []
    for row in rows:
        z_hd = float(row["zHD"])
        z_err = float(row["zHDERR"])
        if 0.35 < z_hd < 0.65 and z_err < 0.01:
            candidates.append(row)
    if not candidates:
        raise RuntimeError("No supernova satisfies the selection rule.")
    return min(candidates, key=lambda row: abs(float(row["zHD"]) - Z_K))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, help="optional local Pantheon+SH0ES.dat")
    args = parser.parse_args()

    omega_k = infer_bounded_omega_m(H0_FIT, H_Z_REF_K, Z_REF)
    omega_lcdm = infer_omega_m(H0_FIT, H_Z_REF_LCDM, Z_REF)
    row = select_supernova(load_rows(args.data))

    z_hd = float(row["zHD"])
    z_hel = float(row["zHEL"])
    mu_obs = float(row["MU_SH0ES"])
    mu_err = float(row["MU_SH0ES_ERR_DIAG"])

    dc_k, dl_k, mu_k = distance_modulus(z_hd, z_hel, omega_k, "K")
    dc_l, dl_l, mu_l = distance_modulus(z_hd, z_hel, omega_lcdm, "LCDM")
    dc_shape, dl_shape, mu_shape = distance_modulus(z_hd, z_hel, omega_k, "LCDM")

    print(f"selected_SN={row['CID']} survey={row['IDSURVEY']}")
    print(f"zHD={z_hd:.5f} zHEL={z_hel:.5f}")
    print(f"mu_obs={mu_obs:.4f} +/- {mu_err:.4f} mag")
    print(f"H0_SH0ES_for_mu={H0_SH0ES:.2f} km/s/Mpc; H0_fit_for_shape={H0_FIT:.2f}")
    print(f"Omega_m0(K)={omega_k:.6f} Omega_X0={1.0 - omega_k:.6f}")
    print(f"Omega_m0(LCDM)={omega_lcdm:.6f} Omega_Lambda0={1.0 - omega_lcdm:.6f}")
    print(f"K_constantG_control: DC={dc_k:.3f} Mpc DL={dl_k:.3f} Mpc mu={mu_k:.5f}")
    print(f"LCDM_control: DC={dc_l:.3f} Mpc DL={dl_l:.3f} Mpc mu={mu_l:.5f}")
    print(f"best_fit_delta_mu_K_minus_LCDM={mu_k - mu_l:+.5f} mag")
    print(f"shape_only_delta_mu_K_minus_LCDM={mu_k - mu_shape:+.5f} mag")
    print(f"obs_minus_K={mu_obs - mu_k:+.5f} mag ({(mu_obs - mu_k) / mu_err:+.3f} diag-sigma)")
    print(f"obs_minus_LCDM={mu_obs - mu_l:+.5f} mag ({(mu_obs - mu_l) / mu_err:+.3f} diag-sigma)")
    print("NOTE: this is a constant-G control, not a test of the full variable-G model.")


if __name__ == "__main__":
    main()
