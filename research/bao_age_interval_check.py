"""Reproduce the variable-G BAO age interval in question one."""

from urllib.request import urlopen

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import differential_evolution


DATA_URL = (
    "https://raw.githubusercontent.com/CobayaSampler/bao_data/"
    "bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/"
)
DATA_NAME = "desi_gaussian_bao_ALL_GCcomb"
C_KM_S = 299792.458
MPC_KM = 3.085677581491367e19
SECONDS_PER_MYR = 31557600 * 1e6


def download_table(suffix, dtype=float):
    with urlopen(DATA_URL + DATA_NAME + suffix, timeout=20) as response:
        return np.loadtxt(response, dtype=dtype)


def log_cosh(value):
    return np.logaddexp(value, -value) - np.log(2)


def expansion_shape(z, params):
    omega_m, n_k, x_k = params
    x = -np.log1p(z)
    log_g = np.logaddexp(0, -n_k * x_k) - np.logaddexp(0, n_k * (x - x_k))
    log_density = 6 / n_k * (
        log_cosh(n_k * x_k / 2) - log_cosh(n_k * (x - x_k) / 2)
    )
    total_density_ratio = omega_m * (1 + z)**3 + (1 - omega_m) * np.exp(log_density)
    return np.sqrt(np.exp(log_g) * total_density_ratio)


def fit_interval(z, kinds, observations, covariance_factor, nodes, bounds):
    points, weights = leggauss(nodes)
    distance_grid = z[:, None] * (1 + points) / 2
    distance_weights = z[:, None] * weights / 2
    whitened_observations = solve_triangular(covariance_factor, observations, lower=True)

    def evaluate(params):
        transverse = np.sum(distance_weights / expansion_shape(distance_grid, params), axis=1)
        radial = 1 / expansion_shape(z, params)
        volume = np.cbrt(z * radial * transverse**2)
        template = np.select(
            [kinds == "DM_over_rs", kinds == "DH_over_rs", kinds == "DV_over_rs"],
            [transverse, radial, volume],
        )
        template = solve_triangular(covariance_factor, template, lower=True)
        scale = (template @ whitened_observations) / (template @ template)
        residual = scale * template - whitened_observations
        return residual @ residual, scale

    def chi_square(params):
        return evaluate(params)[0]

    fits = [
        differential_evolution(chi_square, bounds, seed=seed, tol=1e-9, popsize=20)
        for seed in (5, 17)
    ]
    if not all(fit.success for fit in fits) or abs(fits[0].fun - fits[1].fun) > 1e-6:
        raise RuntimeError("The optimization runs did not agree.")
    best = min(fits, key=lambda fit: fit.fun)
    chi2, scale = evaluate(best.x)
    dimensionless_age = quad(
        lambda redshift: 1 / ((1 + redshift) * expansion_shape(redshift, best.x)),
        0.3793,
        0.4793,
        epsabs=1e-11,
    )[0]
    age_scale = scale * dimensionless_age
    print(
        f"{nodes} nodes: chi2={chi2:.5f}, H0*r_d={C_KM_S / scale:.2f} km/s, "
        f"c*Delta_t/r_d={age_scale:.6f}, "
        f"Delta_t/r_d={age_scale * MPC_KM / C_KM_S / SECONDS_PER_MYR:.6f} Myr/Mpc"
    )
    return age_scale


def main():
    rows = download_table("_mean.txt", dtype=str)
    covariance = download_table("_cov.txt")
    z = rows[:, 0].astype(float)
    observations = rows[:, 1].astype(float)
    kinds = rows[:, 2]
    if len(z) != 13 or covariance.shape != (13, 13):
        raise RuntimeError("Expected 13 DESI DR2 BAO measurements and their covariance.")
    if not np.all(np.isin(kinds, ["DM_over_rs", "DH_over_rs", "DV_over_rs"])):
        raise RuntimeError("Unexpected DESI DR2 observable.")
    factor = cholesky(covariance, lower=True)
    first = fit_interval(z, kinds, observations, factor, 48, [(0, 1), (1e-5, 8), (-5, 4)])
    second = fit_interval(z, kinds, observations, factor, 96, [(0, 1), (1e-5, 16), (-8, 6)])
    if abs(first - second) > 1e-5:
        raise RuntimeError("The two age interval calculations did not agree.")


if __name__ == "__main__":
    main()
