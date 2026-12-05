"""
Electron Dose Profile Metrics

Author: Tordue Imbur
Pittsburg State University

Adapted from master's research analysis scripts
with AI-assisted modifications.

Uses synthetic data only.
Not intended for clinical use.
"""

import numpy as np


def find_crossing(x, y, threshold, side):
    """Find the dose crossing nearest the central axis."""

    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    order = np.argsort(x)
    x = x[order]
    y = y[order]

    if side not in ("left", "right"):
        raise ValueError("Side must be left or right.")

    crossings = []

    for i in range(len(x) - 1):

        j = i + 1

        if (y[i] - threshold) * (y[j] - threshold) <= 0:

            if y[i] == y[j]:
                continue

            xc = x[i] + (
                (threshold - y[i])
                * (x[j] - x[i])
                / (y[j] - y[i])
            )

            if side == "left" and xc < 0:
                crossings.append(xc)

            if side == "right" and xc > 0:
                crossings.append(xc)

    if not crossings:
        raise ValueError(
            f"No {threshold}% crossing found on {side} side."
        )

    if side == "left":
        return max(crossings)

    return min(crossings)


def calculate_metrics(x, relative_dose):
    """Calculate field width, penumbra and field center.

    Positions are in cm.
    Relative doses are normalized to 100% at the central axis.
    """

    left20 = find_crossing(x, relative_dose, 20, "left")
    left50 = find_crossing(x, relative_dose, 50, "left")
    left80 = find_crossing(x, relative_dose, 80, "left")

    right80 = find_crossing(x, relative_dose, 80, "right")
    right50 = find_crossing(x, relative_dose, 50, "right")
    right20 = find_crossing(x, relative_dose, 20, "right")

    return {
        "field_width_mm": 10 * (right50 - left50),
        "left_penumbra_mm": 10 * (left80 - left20),
        "right_penumbra_mm": 10 * (right20 - right80),
        "field_center_cm": (left50 + right50) / 2,
    }


if __name__ == "__main__":

    # Generate a synthetic dose profile
    x = np.linspace(-5, 5, 1001)

    relative_dose = 100 * np.exp(-(x / 2.0) ** 4)

    metrics = calculate_metrics(x, relative_dose)

    print("Synthetic Dose Profile Analysis")
    print("-" * 35)

    print(
        f"Field width: "
        f"{metrics['field_width_mm']:.3f} mm"
    )

    print(
        f"Left penumbra: "
        f"{metrics['left_penumbra_mm']:.3f} mm"
    )

    print(
        f"Right penumbra: "
        f"{metrics['right_penumbra_mm']:.3f} mm"
    )

    print(
        f"Field center: "
        f"{metrics['field_center_cm']:.3f} cm"
    )
