"""
Statistical Smoothing Comparison

Author: Tordue Imbur
Pittsburg State University

Educational demonstration developed with AI assistance.
Uses synthetic dose profiles only.
Not intended for clinical use.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d


def calculate_rmse(reference, calculated):
    return np.sqrt(np.mean((reference - calculated) ** 2))


def calculate_mae(reference, calculated):
    return np.mean(np.abs(reference - calculated))


def apply_smoothing(profile, sigma):
    return gaussian_filter1d(profile, sigma=sigma)


if __name__ == "__main__":

    # Generate synthetic reference dose profile
    x = np.linspace(-5, 5, 501)
    reference = 100 * np.exp(-(x / 2.0) ** 4)

    # Introduce reproducible statistical noise
    rng = np.random.default_rng(42)
    noisy_profile = reference + rng.normal(0, 2, len(x))

    # Illustrative Gaussian smoothing levels
    smoothing_levels = {
        "Low": 1,
        "Medium": 3,
        "High": 6
    }

    plt.figure(figsize=(10, 6))

    plt.plot(x, reference, label="Reference", linewidth=2)
    plt.plot(x, noisy_profile, label="Unsmoothed", alpha=0.4)

    print("Synthetic Dose Profile Comparison")
    print("-" * 45)

    print(f"Unsmoothed RMSE: {calculate_rmse(reference, noisy_profile):.3f}")
    print(f"Unsmoothed MAE: {calculate_mae(reference, noisy_profile):.3f}")

    for level, sigma in smoothing_levels.items():

        smoothed = apply_smoothing(noisy_profile, sigma)

        rmse = calculate_rmse(reference, smoothed)
        mae = calculate_mae(reference, smoothed)

        print(f"{level} smoothing:")
        print(f"  RMSE: {rmse:.3f}")
        print(f"  MAE:  {mae:.3f}")

        plt.plot(x, smoothed, label=f"{level} smoothing")

    plt.xlabel("Position (cm)")
    plt.ylabel("Relative Dose (%)")
    plt.title("Statistical Smoothing of Synthetic Dose Profiles")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("smoothing_comparison.png", dpi=300)
    plt.show()
