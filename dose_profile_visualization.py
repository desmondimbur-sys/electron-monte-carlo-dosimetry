"""
Electron Dose Profile Visualization

Author: Tordue Imbur
Pittsburg State University

Educational demonstration developed with AI assistance.
Uses synthetic data only.
Not intended for clinical use.
"""

import numpy as np
import matplotlib.pyplot as plt

# Generate spatial coordinates
x = np.linspace(-5, 5, 501)

# Generate synthetic dose profiles
reference = 100 * np.exp(-(x / 2.0) ** 4)
calculated = 100 * np.exp(-(x / 2.05) ** 4)

# Calculate dose difference
difference = calculated - reference

# Plot dose profiles
plt.figure(figsize=(10, 6))

plt.plot(x, reference, label="Reference Profile",
         linewidth=2)

plt.plot(x, calculated, label="Calculated Profile",
         linestyle="--", linewidth=2)

plt.xlabel("Position (cm)")
plt.ylabel("Relative Dose (%)")
plt.title("Synthetic Electron Beam Dose Profiles")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("dose_profiles.png", dpi=300)

# Plot dose difference
plt.figure(figsize=(10, 5))

plt.plot(x, difference, label="Dose Difference")
plt.axhline(0, linestyle="--", color="black")

plt.xlabel("Position (cm)")
plt.ylabel("Dose Difference (percentage points)")
plt.title("Dose Profile Difference Analysis")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("dose_difference.png", dpi=300)

plt.show()
