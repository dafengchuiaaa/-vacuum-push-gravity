"""Reproduce the coaxial tungsten-disk example in weak-field-superposition.md."""

import argparse
from dataclasses import dataclass
import math
from pathlib import Path


G = 6.67430e-11
ECLIPSE_LIMIT = 2.6e-16  # m²/kg, conditional on the Majorana correspondence
GRAVIMETER_SENSITIVITY = 2.7e-8  # m/s², published reference scale
ANGULAR_SAMPLES_PER_INTERVAL = 2048
AZIMUTH_FACTOR = 2 * math.pi * G


@dataclass(frozen=True)
class Disk:
    radius: float
    thickness: float
    distance: float
    density: float

    def edge_cosines(self) -> tuple[float, float]:
        near = self.distance - self.thickness / 2
        far = self.distance + self.thickness / 2
        return near / math.hypot(near, self.radius), far / math.hypot(far, self.radius)

    def mass_column(self, cosine: float) -> float:
        near = (self.distance - self.thickness / 2) / cosine
        far = (self.distance + self.thickness / 2) / cosine
        side = self.radius / math.sqrt((1 - cosine) * (1 + cosine))
        return self.density * max(0.0, min(far, side) - near)

    def linear_acceleration(self) -> float:
        near = self.distance - self.thickness / 2
        far = self.distance + self.thickness / 2
        return AZIMUTH_FACTOR * self.density * (
            self.thickness + math.hypot(near, self.radius) - math.hypot(far, self.radius)
        )


def overlap_quadrature(near_disk: Disk, far_disk: Disk) -> list[tuple[float, float, float]]:
    edges = sorted({0.0, 1.0, *near_disk.edge_cosines(), *far_disk.edge_cosines()})
    samples = []
    for lower, upper in zip(edges, edges[1:]):
        width = (upper - lower) / ANGULAR_SAMPLES_PER_INTERVAL
        for index in range(ANGULAR_SAMPLES_PER_INTERVAL):
            cosine = lower + (index + 0.5) * width
            near_column = near_disk.mass_column(cosine)
            far_column = far_disk.mass_column(cosine)
            if near_column > 0 and far_column > 0:
                samples.append((width * cosine, near_column, far_column))
    return samples


def linear_signal_slope(samples: list[tuple[float, float, float]]) -> float:
    return AZIMUTH_FACTOR * math.fsum(
        weight * near * far for weight, near, far in samples
    )


def signal_magnitude(kappa_m: float, samples: list[tuple[float, float, float]]) -> float:
    if kappa_m == 0:
        return 0.0
    # expm1 preserves the small difference from one at the eclipse limit.
    return (AZIMUTH_FACTOR / kappa_m) * math.fsum(
        weight * math.expm1(-kappa_m * near) * math.expm1(-kappa_m * far)
        for weight, near, far in samples
    )


def save_plot(path: Path, coefficients: list[float], signals: list[float]) -> None:
    try:
        import matplotlib
    except ModuleNotFoundError as error:
        raise SystemExit("Plotting requires Matplotlib. Install it or omit --plot.") from error

    matplotlib.use("Agg")
    matplotlib.rcParams["svg.hashsalt"] = "space-push-dual-disk"
    from matplotlib import pyplot as plt

    figure, axis = plt.subplots(figsize=(8, 4.5), layout="constrained")
    axis.loglog(coefficients, signals, color="#126c84", lw=2, label="Exact two-disk signal")
    axis.axvspan(coefficients[0], ECLIPSE_LIMIT, color="#126c84", alpha=0.10)
    axis.axvline(
        ECLIPSE_LIMIT, color="#424a53", ls="--", label="Conditional historical eclipse limit"
    )
    axis.axhline(
        GRAVIMETER_SENSITIVITY, color="#a34122", ls=":",
        label="Published gravimeter sensitivity (reference)"
    )
    axis.set(
        xlabel=r"Shielding coefficient $\kappa_m$ ($\mathrm{m^2/kg}$)",
        ylabel=r"Cross-signal magnitude $|\Delta g_z|$ ($\mathrm{m/s^2}$)",
    )
    axis.set_xlim(coefficients[0], coefficients[-1])
    axis.grid(True, alpha=0.20)
    axis.legend(loc="lower right")
    figure.savefig(path, metadata={"Date": None} if path.suffix.lower() == ".svg" else None)
    plt.close(figure)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", type=Path, help="write the signal curve to a file")
    args = parser.parse_args()

    near_disk = Disk(radius=0.10, thickness=0.010, distance=0.20, density=19_300)
    far_disk = Disk(radius=0.10, thickness=0.010, distance=0.40, density=19_300)
    samples = overlap_quadrature(near_disk, far_disk)
    coefficients = [10 ** (-19 + index / 40) for index in range(721)]
    signals = [signal_magnitude(kappa_m, samples) for kappa_m in coefficients]
    peak_index = signals.index(max(signals))

    print(f"Near disk, linear acceleration: {near_disk.linear_acceleration():.6e} m/s²")
    print(f"Far disk, linear acceleration: {far_disk.linear_acceleration():.6e} m/s²")
    print(f"Small-kappa_m signal slope: {linear_signal_slope(samples):.6e} kg/(m s²)")
    print(f"Signal at the eclipse limit: {signal_magnitude(ECLIPSE_LIMIT, samples):.6e} m/s²")
    print(f"Largest signal on the grid: {signals[peak_index]:.6e} m/s²")
    print(f"kappa_m at the grid peak: {coefficients[peak_index]:.6e} m²/kg")
    if args.plot:
        save_plot(args.plot, coefficients, signals)


if __name__ == "__main__":
    main()
