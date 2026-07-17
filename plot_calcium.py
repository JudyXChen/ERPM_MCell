"""Plot calcium traces from the IP3R homog MCell run, averaged across seeds.

Produces figures in results/flux/:
  1. er_cyto_calcium.png        -- ER and cytosolic Ca2+ (molecule counts)
  2. open_channels.png          -- RyR and IP3R open counts
  3. ip3r_open_channels.png     -- IP3R open channels vs single-subunit-in-110
  4. er_calcium_ode_vs_mcell.png -- MCell ER depletion vs the ODE (normalized).
                                    Only written when --ode-csv is given.

Data files (per seed, columns = [time_s, molecule_count]):
  Ca2_ER_SA.dat        -> ER luminal calcium
  Ca2_World.dat        -> cytosolic free calcium
  RyR_O_World.dat      -> open RyR channels
  IP3R_open_World.dat  -> open IP3R channels (all three subunits in 110)
  IP3R_s1_110_World.dat-> channels with subunit s1 in 110 (old-model analogue)

Usage:
  python plot_calcium.py [--ode-csv PATH]

The ODE overlay is skipped unless --ode-csv points at an ERPM traces.csv; it lives
in a different repo and is not present on a compute server.
"""
import argparse
import csv
import glob
import os

import numpy as np
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
REACT = os.path.join(HERE, "react_data")

# Output lands inside this repo, next to the model. The original walked up for a
# .git directory and wrote to <repo>/Data/Flux, which silently retargets whichever
# repo the model happens to be nested in.
OUTDIR = os.path.join(HERE, "results", "flux")
os.makedirs(OUTDIR, exist_ok=True)


def load_mean(fname):
    """Return (time_s, mean, std, n_seeds) for `fname` averaged across seeds."""
    traces, time = [], None
    for sd in sorted(glob.glob(os.path.join(REACT, "seed_*"))):
        p = os.path.join(sd, fname)
        if not os.path.exists(p):
            continue
        d = np.loadtxt(p)
        if time is None:
            time = d[:, 0]
        traces.append(d[:, 1])
    traces = np.array(traces)
    return time, traces.mean(axis=0), traces.std(axis=0), len(traces)


def load_ode(csv_path, column):
    """Return (time_s, values) for one column of the ODE traces CSV."""
    with open(csv_path) as fh:
        rows = list(csv.reader(fh))
    header = rows[0]
    ci, ti = header.index(column), header.index("t")
    t = np.array([float(r[ti]) for r in rows[1:]])
    v = np.array([float(r[ci]) for r in rows[1:]])
    return t, v


def _twopanel(specs, suptitle_specs, out):
    """Two side-by-side mean +/-1 SD panels; `specs` = [(mean, std, color, title, ylabel)]."""
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    for ax, (tms, mean, std, color, title, ylabel) in zip(axes, specs):
        ax.plot(tms, mean, color=color, lw=2, label="mean")
        ax.fill_between(tms, mean - std, mean + std, color=color, alpha=0.2,
                        label="±1 SD")
        ax.set_title(title)
        ax.set_xlabel("time (ms)")
        ax.set_ylabel(ylabel)
        ax.legend(loc="best")
    fig.tight_layout()
    path = os.path.join(OUTDIR, out)
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved -> {path}")


def plot_er_cyto():
    """ER and cytosolic calcium (molecule counts), mean +/-1 SD across seeds."""
    t, er_mean, er_std, n = load_mean("Ca2_ER_SA.dat")
    _, cy_mean, cy_std, _ = load_mean("Ca2_World.dat")
    tms = t * 1e3  # s -> ms

    print(f"ER   Ca2 ({n} seeds): {er_mean[0]:.0f} -> {er_mean[-1]:.0f} molecules")
    print(f"Cyto Ca2 ({n} seeds): {cy_mean[0]:.0f} -> {cy_mean[-1]:.0f} molecules")

    _twopanel(
        [(tms, er_mean, er_std, "C3", "ER calcium", "Ca$^{2+}$ (molecules)"),
         (tms, cy_mean, cy_std, "C0", "Cytosolic calcium", "Ca$^{2+}$ (molecules)")],
        None, "er_cyto_calcium.png")


def plot_open_channels():
    """RyR and IP3R open counts vs time, mean +/-1 SD across seeds."""
    t, ryr_mean, ryr_std, n = load_mean("RyR_O_World.dat")
    _, ip3r_mean, ip3r_std, _ = load_mean("IP3R_open_World.dat")
    tms = t * 1e3  # s -> ms

    print(f"RyR  open ({n} seeds): peak {ryr_mean.max():.1f} channels")
    print(f"IP3R open ({n} seeds): peak {ip3r_mean.max():.1f} channels")

    _twopanel(
        [(tms, ryr_mean, ryr_std, "C1", "RyR open", "open channels (count)"),
         (tms, ip3r_mean, ip3r_std, "C2", "IP3R open", "open channels (count)")],
        None, "open_channels.png")


def plot_ip3r_open():
    """Open IP3R channels vs single-subunit-in-110, showing the effect of cubing.

    IP3R(s1~110) counts channels with subunit s1 in 110 regardless of the other two
    -- the direct analogue of the published model's IP3R_110 observable, which let a
    single subunit conduct. IP3R(s1~110,s2~110,s3~110) requires all three, which is
    the DYK gate. The gap between the two curves is the bug being fixed.
    """
    t, open_mean, open_std, n = load_mean("IP3R_open_World.dat")
    _, s1_mean, s1_std, _ = load_mean("IP3R_s1_110_World.dat")
    tms = t * 1e3

    subs = {}
    for s in ("s1", "s2", "s3"):
        try:
            _, m_, _, _ = load_mean(f"IP3R_{s}_110_World.dat")
            subs[s] = m_
        except (IndexError, ValueError):
            pass

    print(f"IP3R open channels ({n} seeds): peak {open_mean.max():.3f}, "
          f"final {open_mean[-1]:.3f}")
    print(f"IP3R single subunit in 110:     peak {s1_mean.max():.3f}, "
          f"final {s1_mean[-1]:.3f}")
    if len(subs) == 3:
        # Statistical-equivalence check: the three subunits are independent and
        # identically parameterized, so these agree in distribution but not exactly.
        means = {s: v.mean() for s, v in subs.items()}
        spread = max(means.values()) - min(means.values())
        print(f"subunit time-means s1/s2/s3: "
              + " ".join(f"{s}={v:.3f}" for s, v in means.items())
              + f"  (spread {spread:.3f})")

    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.plot(tms, s1_mean, color="C0", lw=2,
            label="1 subunit in 110  (published model's gate)")
    ax.fill_between(tms, s1_mean - s1_std, s1_mean + s1_std, color="C0", alpha=0.2)
    ax.plot(tms, open_mean, color="C2", lw=2,
            label="all 3 subunits in 110  (DYK open channel)")
    ax.fill_between(tms, open_mean - open_std, open_mean + open_std,
                    color="C2", alpha=0.2)
    ax.axhline(1.0, color="k", lw=0.6, ls=":", alpha=0.6)
    ax.text(tms[-1], 1.0, " 1 channel", va="bottom", ha="right", fontsize=8,
            alpha=0.7)
    ax.set_xlabel("time (ms)")
    ax.set_ylabel("channels (count)")
    ax.set_title("IP3R open channels: effect of requiring all three subunits")
    ax.legend(loc="best", fontsize=9)
    ax.margins(x=0)
    fig.tight_layout()
    path = os.path.join(OUTDIR, "ip3r_open_channels.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved -> {path}")


def plot_er_ode_vs_mcell(ode_csv):
    """MCell ER depletion vs ODE (SOCE off), each normalized to its t=0 value."""
    if not ode_csv:
        print("Skipping ODE overlay: no --ode-csv given")
        return
    if not os.path.exists(ode_csv):
        print(f"Skipping ODE overlay: {ode_csv} not found")
        return
    ODE_CSV = ode_csv

    t, er_mean, er_std, _ = load_mean("Ca2_ER_SA.dat")
    mc_tms = t * 1e3
    mc_norm = er_mean / er_mean[0]
    mc_norm_std = er_std / er_mean[0]

    ode_t, ode_caer = load_ode(ODE_CSV, "Ca_ER")
    ode_tms = ode_t * 1e3
    ode_norm = ode_caer / ode_caer[0]

    print(f"MCell mean ER: {er_mean[0]:.0f} -> {er_mean[-1]:.0f} "
          f"({100 * (1 - mc_norm[-1]):.1f}% depletion)")
    print(f"ODE  Ca_ER:    {ode_caer[0] * 1e6:.1f} uM -> {ode_caer[-1] * 1e6:.1f} uM "
          f"({100 * (1 - ode_norm[-1]):.1f}% depletion)")

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(mc_tms, mc_norm, color="C3", lw=2, label="MCell mean")
    ax.fill_between(mc_tms, mc_norm - mc_norm_std, mc_norm + mc_norm_std,
                    color="C3", alpha=0.2, label="MCell ±1 SD")
    ax.plot(ode_tms, ode_norm, color="C0", lw=2, ls="--", label="ODE (SOCE off)")
    ax.axhline(1.0, color="k", lw=0.5, alpha=0.4)
    ax.set_xlabel("time (ms)")
    ax.set_ylabel("Normalized ER Ca$^{2+}$")
    ax.legend(loc="lower left")

    fig.tight_layout()
    path = os.path.join(OUTDIR, "er_calcium_ode_vs_mcell.png")
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved -> {path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument(
        "--ode-csv", default=None, metavar="PATH",
        help="ERPM ODE traces.csv for the MCell-vs-ODE ER overlay. Lives in a "
             "different repo; the overlay is skipped when this is not given.")
    args = ap.parse_args()

    plot_er_cyto()
    plot_open_channels()
    plot_ip3r_open()
    plot_er_ode_vs_mcell(args.ode_csv)
