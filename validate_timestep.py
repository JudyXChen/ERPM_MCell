"""Validate the 1e-7 timestep against the 1e-8 baseline over the first 35 ms.

Compares the same seed run at TIME_STEP=1e-8 (baseline, backed up) vs
TIME_STEP=1e-7 (validation). If the ER calcium (and key drivers) overlay, the
bigger timestep is safe for the 1 s production run.
"""
import os
import numpy as np
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "react_data_35ms_1e-8_baseline", "seed_00001")
VAL = os.path.join(HERE, "react_data", "seed_00001")

# (file, label) for the panels we care about
SPECIES = [
    ("Ca2_ER_SA.dat", "ER Ca$^{2+}$ (Ca2_ER)"),
    ("Ca2_World.dat", "cytosolic Ca$^{2+}$"),
    ("RyR_O_World.dat", "RyR open"),
    ("IP3R_110_World.dat", "IP3R open (110)"),
]


def load(d, f):
    a = np.loadtxt(os.path.join(d, f))
    return a[:, 0] * 1e3, a[:, 1]  # ms, count


fig, axes = plt.subplots(2, 2, figsize=(12, 8))
for ax, (fname, label) in zip(axes.ravel(), SPECIES):
    tb, cb = load(BASE, fname)
    tv, cv = load(VAL, fname)
    ax.plot(tb, cb, color="C0", lw=1.2, label="1e-8 baseline")
    ax.plot(tv, cv, color="C3", lw=1.2, ls="--", label="1e-7 validation")
    ax.set_xlabel("time (ms)")
    ax.set_ylabel(label)
    ax.legend(fontsize=8)
    # quick divergence metric on the ER panel
    if fname == "Ca2_ER_SA.dat":
        print(f"ER baseline end (1e-8): {cb[-1]:.0f}")
        print(f"ER validation end (1e-7): {cv[-1]:.0f}")
        print(f"end difference: {cv[-1]-cb[-1]:+.0f} "
              f"({100*(cv[-1]-cb[-1])/cb[0]:+.1f}% of initial)")

fig.tight_layout()
out = os.path.join(HERE, "timestep_validation_35ms.png")
fig.savefig(out, dpi=150)
print(f"Saved -> {out}")
