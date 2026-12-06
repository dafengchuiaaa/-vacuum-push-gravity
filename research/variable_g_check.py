"""Reproduce radial BAO checks with fixed density shapes.

For a flat background written as

    H(z)^2 / H0^2 = [G(z) / G0] * S(z),
    S(z) = Omega_m0 * (1+z)^3 + Omega_X0 * R_X(z),

radial BAO ratios determine H(z)/H(z_ref) without H0 or r_d. This script
therefore infers the required G(z)/G(z_ref) from the published DESI DR2
measurements and the historical or variable-G storage fit, with each density
shape held fixed. It also reports the historical absolute
combination H0*sqrt(G(z)/G0) allowed by the published galaxy-age measurements.
Only the Python standard library is required.
"""

from __future__ import annotations

import math
import urllib.request


BASE_URL = (
    "https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/"
    "desi_bao_dr2/"
)
MEAN_FILE = "desi_gaussian_bao_ALL_GCcomb_mean.txt"
COV_FILE = "desi_gaussian_bao_ALL_GCcomb_cov.txt"
C_KM_S = 299792.458
Z_REF = 0.51
SAMPLES = (
    ("DES-Dovekie", 0.8671, 0.4229, 0.3131968112),
    ("Pantheon+", 0.7269, 0.4289, 0.3118808557),
)
JOINT_STORAGE = (
    "Pantheon+ + DESI DR2, variable-G storage",
    0.2105,
    1.0 / 0.3417 - 1.0,
    0.2621,
)


def fetch_text(filename: str) -> list[str]:
    return urllib.request.urlopen(BASE_URL + filename).read().decode("utf-8").splitlines()


def storage_ratio(z: float, n_k: float, z_k: float) -> float:
    x = -math.log1p(z)
    x_k = -math.log1p(z_k)
    return (
        math.cosh(n_k * x_k / 2.0)
        / math.cosh(n_k * (x - x_k) / 2.0)
    ) ** (6.0 / n_k)


def load_radial_bao() -> tuple[list[tuple[float, float]], list[list[float]], list[int]]:
    mean_rows = []
    radial_indices = []
    for line in fetch_text(MEAN_FILE):
        if not line.strip() or line.startswith("#"):
            continue
        z, value, quantity = line.split()
        mean_rows.append((float(z), float(value), quantity))
        if quantity == "DH_over_rs":
            radial_indices.append(len(mean_rows) - 1)

    covariance = [
        [float(value) for value in line.split()]
        for line in fetch_text(COV_FILE)
        if line.strip()
    ]
    radial = [(mean_rows[index][0], mean_rows[index][1]) for index in radial_indices]
    return radial, covariance, radial_indices


def main() -> None:
    radial, covariance, indices = load_radial_bao()
    count = len(radial)
    q = [value for _, value in radial]
    h_times_rd = [C_KM_S / value for value in q]
    sigma_h_times_rd = [
        h_times_rd[i] * math.sqrt(covariance[indices[i]][indices[i]]) / q[i]
        for i in range(count)
    ]

    reference = next(i for i, (z, _) in enumerate(radial) if abs(z - Z_REF) < 1e-8)
    h_ratio = [1.0] * count
    sigma_h_ratio = [0.0] * count
    for i in range(count):
        if i == reference:
            continue
        h_ratio[i] = q[reference] / q[i]
        gradient = [0.0] * count
        gradient[reference] = h_ratio[i] / q[reference]
        gradient[i] = -h_ratio[i] / q[i]
        variance = sum(
            gradient[a] * covariance[indices[a]][indices[b]] * gradient[b]
            for a in range(count)
            for b in range(count)
        )
        sigma_h_ratio[i] = math.sqrt(variance)

    print("z Hrd sigma_Hrd H_ratio sigma_H_ratio")
    for i, (z, _) in enumerate(radial):
        print(f"{z:.3f} {h_times_rd[i]:.3f} {sigma_h_times_rd[i]:.3f} "
              f"{h_ratio[i]:.6f} {sigma_h_ratio[i]:.6f}")

    for name, n_k, z_k, omega_m in (*SAMPLES, JOINT_STORAGE):
        density_shape = [
            omega_m * (1.0 + z) ** 3
            + (1.0 - omega_m) * storage_ratio(z, n_k, z_k)
            for z, _ in radial
        ]
        print(f"\n{name}: fixed Omega_m0={omega_m:.6f}")
        print("z G(z)/G(z_ref) sigma")
        for i, (z, _) in enumerate(radial):
            g_ratio = (
                h_ratio[i] ** 2
                * density_shape[reference]
                / density_shape[i]
            )
            sigma_g = (
                2.0 * g_ratio * sigma_h_ratio[i] / h_ratio[i]
                if i != reference
                else 0.0
            )
            print(f"{z:.3f} {g_ratio:.6f} {sigma_g:.6f}")

    z_age = 0.4293
    print("\nGalaxy-age absolute combination H0*sqrt(G(z)/G0):")
    for name, n_k, z_k, omega_m in SAMPLES:
        density_shape = (
            omega_m * (1.0 + z_age) ** 3
            + (1.0 - omega_m) * storage_ratio(z_age, n_k, z_k)
        )
        root_density = math.sqrt(density_shape)
        for model, h_z, sigma_h_z in (("M11", 91.8, 5.3), ("BC03", 85.7, 5.2)):
            value = h_z / root_density
            sigma = sigma_h_z / root_density
            print(f"{name} {model}: {value:.3f} +/- {sigma:.3f} km/s/Mpc")
    print("\nThe ratios use a fixed density shape and are correlated.")
    print("Radial BAO constrain H0*r_d once the expansion shape is fixed.")


if __name__ == "__main__":
    main()
