"""
Dose Agreement Analysis

Author: Tordue Imbur
Pittsburg State University

Adapted from master's research analysis scripts
with AI-assisted modifications for public demonstration.

Uses synthetic data only.
Not intended for clinical use.
"""

import numpy as np

THRESHOLD_PERCENT = 10.0
SEARCH_STEP_MM = 0.1


def calculate_errors(ref_x, ref_dose, eval_x, eval_dose):
    """Calculate MAE and RMSE between dose profiles."""

    valid = (
        (ref_x >= eval_x.min())
        & (ref_x <= eval_x.max())
        & (ref_dose >= THRESHOLD_PERCENT)
    )

    measured = ref_dose[valid]

    calculated = np.interp(
        ref_x[valid], eval_x, eval_dose
    )

    if len(measured) == 0:
        raise ValueError("No valid comparison points.")

    differences = calculated - measured

    mae = np.mean(np.abs(differences))
    rmse = np.sqrt(np.mean(differences ** 2))

    return mae, rmse, len(measured)


def gamma_1d(
    ref_x, ref_dose,
    eval_x, eval_dose,
    dose_criterion_percent,
    distance_criterion_mm
):
    """Calculate approximate one-dimensional global gamma.

    Positions are in cm.
    Doses are normalized to 100% at the central axis.
    """

    step_cm = SEARCH_STEP_MM / 10.0
    distance_cm = distance_criterion_mm / 10.0

    valid = (
        (ref_dose >= THRESHOLD_PERCENT)
        & (ref_x >= eval_x.min())
        & (ref_x <= eval_x.max())
    )

    reference_positions = ref_x[valid]
    reference_doses = ref_dose[valid]

    gamma_values = []

    for x_ref, dose_ref in zip(
        reference_positions, reference_doses
    ):

        lower = max(
            eval_x.min(),
            x_ref - 3.0 * distance_cm
        )

        upper = min(
            eval_x.max(),
            x_ref + 3.0 * distance_cm
        )

        n = max(
            2,
            int(np.ceil((upper - lower) / step_cm)) + 1
        )

        search_x = np.linspace(lower, upper, n)

        search_dose = np.interp(
            search_x, eval_x, eval_dose
        )

        spatial_term = (
            (search_x - x_ref) / distance_cm
        ) ** 2

        dose_term = (
            (search_dose - dose_ref)
            / dose_criterion_percent
        ) ** 2

        gamma = np.sqrt(spatial_term + dose_term)

        gamma_values.append(np.min(gamma))

    gamma_values = np.asarray(gamma_values)

    if gamma_values.size == 0:
        raise ValueError("No gamma evaluation points.")

    passing_rate = (
        100.0 * np.mean(gamma_values <= 1.0)
    )

    return reference_positions, gamma_values, passing_rate


if __name__ == "__main__":

    # Synthetic demonstration profiles
    x = np.linspace(-5, 5, 201)

    reference = 100 * np.exp(-(x / 2.0) ** 4)
    evaluation = 100 * np.exp(-(x / 2.05) ** 4)

    mae, rmse, points = calculate_errors(
        x, reference, x, evaluation
    )

    print("Synthetic Dose Agreement Analysis")
    print(f"Comparison points: {points}")
    print(f"MAE: {mae:.3f} percentage points")
    print(f"RMSE: {rmse:.3f} percentage points")

    for dose, distance in [(3, 3), (2, 2), (1, 1)]:

        _, _, passing_rate = gamma_1d(
            x, reference,
            x, evaluation,
            dose, distance
        )

        print(
            f"Gamma {dose}%/{distance} mm: "
            f"{passing_rate:.2f}%"
        )
