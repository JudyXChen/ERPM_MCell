#!/usr/bin/env python3
"""Plot cytosolic and ER calcium and the Ca flux decomposition for one MCell seed.

Same pathway groups, sign convention (+ into the compartment) and plot style as
ERPM scripts/er_flux_decomp.py. Every flux comes from an MCell event counter
(cumulative reaction counts, observables.py) differentiated over a short window,
not from rate laws, so it is the actual number of ions moved.

    ER      SERCA        net Ca released into the lumen by SERCA (y2->y1, y1->y0 minus reverse)
            ER leak      SA_membrane leak (ER -> cyto)
            IP3R, RyR    channel flux (RyR net of the reverse rule)
    cytosol PM influx    VSCC + NMDAR + PMCA leak + NCX leak + Orai
            PM efflux    net Ca binding to PMCA and NCX (as in the ODE: P_bind, N_bind)
                         = d(PMCA1 + NCX1)/dt + translocation events
            ER exchange  ER leak + IP3R + RyR (into the cytosol)
            SERCA binding  net cytosolic Ca binding to SERCA (x0->x1, x1->x2)
            buffering    d(CaBm + CaBf)/dt
            Ca decay     Ca2Null (k_Ca_N lumped sink)
Unlisted cytosolic Ca binders (RyR/IP3R/PLC Ca sites) appear only as the gap
between 'net' and the recorded change; its size is printed.

Figures follow ERPM doc/PLOTTING.md by calling the ODE's own plotters
(scripts/plot_ode0d.plot_one, scripts/er_flux_decomp.plot_flux_rates): one panel per PNG,
viewing copy in results/, clean 3x3 in panel in results/fig/, legends exported separately.

Usage: python tools/plot_run.py runs/35ms_seed1 [--seed 1] [--smooth-ms 0.1]
Writes into <run>/results/ (and results/fig/):
    ca_cyto.png, ca_cyto_norm.png, ca_er.png   same names and style as the ODE (plot_ode0d.py)
    ca_spine.png                               MCell only: free Ca in the spine cytosol
    stimulus_voltage.png                       V_m(t) the run used (from its VSCC gating table)
    flux_rates_{er,cyto}_<span>.png            as ODE er_flux_decomp.plot_flux_rates
    budget.csv                                 the plotted numbers
"""

import argparse
import importlib.util
import json
import os
import sys
import types

import numpy as np
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), "ERPM"))

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from scripts import plot_style  # noqa: E402  (ERPM/scripts/plot_style.py)
from scripts.plot_ode0d import plot_one  # noqa: E402
from scripts.er_flux_decomp import plot_flux_rates  # noqa: E402

N_A = 6.02214076e23


def load_mesh(geo_dir, fname, objname):
    class _O:
        def __init__(self, **kw):
            self.__dict__.update(kw)
    fake = types.ModuleType("mcell")
    fake.GeometryObject = _O
    fake.SurfaceRegion = _O
    saved = sys.modules.get("mcell")
    sys.modules["mcell"] = fake
    try:
        spec = importlib.util.spec_from_file_location("_g", os.path.join(geo_dir, fname))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        if saved is None:
            del sys.modules["mcell"]
        else:
            sys.modules["mcell"] = saved
    o = getattr(mod, objname)
    return np.array(o.vertex_list, float), np.array(o.wall_list)


def volume_above(V, F, z0):
    """Volume of a closed mesh with z > z0 (divergence theorem with field (0, 0, z - z0);
    the cut plane contributes nothing because z - z0 = 0 there)."""
    total = 0.0
    for tri in V[F]:
        above = tri[:, 2] > z0
        if not above.any():
            continue
        if above.all():
            polys = [tri]
        else:  # clip the triangle to z > z0
            pts = []
            for k in range(3):
                p, q = tri[k], tri[(k + 1) % 3]
                if p[2] > z0:
                    pts.append(p)
                if (p[2] > z0) != (q[2] > z0):
                    s = (z0 - p[2]) / (q[2] - p[2])
                    pts.append(p + s * (q - p))
            polys = [np.array([pts[0], pts[i], pts[i + 1]]) for i in range(1, len(pts) - 1)]
        for a, b, c in polys:
            az = 0.5 * np.cross(b - a, c - a)[2]
            total += az * ((a[2] + b[2] + c[2]) / 3.0 - z0)
    return total


def voltage_from_run(run):
    """V_m(t) (mV) the run used, recovered from its vscc_1_forward_scaled table (8080*exp(V/49.14))."""
    src = open(os.path.join(run, "parameters.py")).read()
    i = src.find("vscc_1_forward_scaled = [")
    if i < 0:
        return None
    j = src.index("] # vscc_1_forward_scaled", i)
    tab = np.array(eval(src[i + len("vscc_1_forward_scaled = "):j + 1]), float)
    tab = tab[tab[:, 1] > 0]
    return np.column_stack([tab[:, 0], 49.14 * np.log(tab[:, 1] / 8080.0)])


def read(seed_dir, name):
    d = np.loadtxt(os.path.join(seed_dir, name + ".dat"))
    return d[:, 0], d[:, 1]


def rate(t, cum, window):
    """Box-filtered rate of a cumulative count: (C(t+w/2) - C(t-w/2)) / w (ions/s)."""
    lo = np.interp(t - window / 2, t, cum)
    hi = np.interp(t + window / 2, t, cum)
    w = np.minimum(t + window / 2, t[-1]) - np.maximum(t - window / 2, t[0])
    return (hi - lo) / np.where(w > 0, w, np.nan)


ORDER = {
    "ER": ("SERCA", "ER leak", "IP3R", "RyR"),
    "cytosol": ("PM influx", "PM efflux", "ER exchange", "SERCA binding", "buffering", "Ca decay"),
}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run", help="run directory (holds react_data/ and geometry/)")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--smooth-ms", type=float, default=0.1, help="rate window (ms)")
    args = ap.parse_args()

    run = os.path.abspath(args.run)
    sd = os.path.join(run, "react_data", f"seed_{args.seed:05d}")
    out = os.path.join(run, "results")
    os.makedirs(out, exist_ok=True)
    w = args.smooth_ms * 1e-3

    # ---- volumes
    geo = os.path.join(run, "geometry")
    summ = json.load(open(os.path.join(geo, "geometry_summary.json")))["objects"]
    V_er = summ["SA"]["volume_um3"]
    V_cyto = summ["Mushroom_dendrite"]["volume_um3"] - V_er
    Vt, Ft = load_mesh(geo, "Mushroom_transparent.py", "Mushroom_transparent")
    Vs, Fs = load_mesh(geo, "SA.py", "SA")
    a, b, c = Vt[Ft[:, 0]], Vt[Ft[:, 1]], Vt[Ft[:, 2]]
    V_spine_total = float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6.0)
    z_base = Vt[:, 2].min()
    V_spine = V_spine_total - volume_above(Vs, Fs, z_base)
    to_uM = lambda n, v: n / (N_A * v * 1e-15) * 1e6  # noqa: E731
    print(f"volumes (um^3): cytosol {V_cyto:.4f}, spine cytosol {V_spine:.4f}, ER {V_er:.4f}")

    # ---- concentrations
    t, ca_all = read(sd, "Ca2_World")
    _, ca_spine = read(sd, "Ca2_Mushroom_transparent")
    _, ca_er = read(sd, "Ca2_ER_World")
    end = t[-1]
    scale, unit = plot_style.time_unit(end)
    plot_style.apply_style(plt)
    t_axis, xlabel = t * scale, f"Time ({unit})"
    ca_c = to_uM(ca_all, V_cyto)
    blue, purple = plot_style.color_for("Ca_c"), plot_style.color_for("Ca_ER")
    plot_one(Path(out), t_axis, ca_c, "ca_cyto.png", r"$[Ca^{2+}]_{cyto}$ (µM)", blue, xlabel=xlabel)
    plot_one(Path(out), t_axis, ca_c / ca_c.max(), "ca_cyto_norm.png", r"Normalized $[Ca^{2+}]_{cyto}$",
             blue, xlabel=xlabel)
    plot_one(Path(out), t_axis, to_uM(ca_spine, V_spine), "ca_spine.png", r"$[Ca^{2+}]_{spine}$ (µM)",
             blue, xlabel=xlabel)
    plot_one(Path(out), t_axis, to_uM(ca_er, V_er), "ca_er.png", r"$[Ca^{2+}]_{ER}$ (µM)", purple,
             xlabel=xlabel)
    vt = voltage_from_run(run)
    if vt is not None:
        sel = vt[:, 0] <= end
        plot_one(Path(out), vt[sel, 0] * scale, vt[sel, 1], "stimulus_voltage.png", "V_m (mV)",
                 plot_style.color_for("V_m"), xlabel=xlabel)

    # ---- fluxes (ions/s, + into the compartment)
    def r(name):
        tt, cum = read(sd, name)
        return rate(t, np.interp(t, tt, cum), w)

    def dstate(name):
        tt, n = read(sd, name)
        return rate(t, np.interp(t, tt, n), w)

    serca_lumen = r("SERCA_flux_World")
    er_leak = r("SERCA_leak_World")
    ip3r = r("IP3R_flux_World")
    ryr = r("RyR_flux_net_World")
    flux = {
        "ER": {"SERCA": serca_lumen, "ER leak": -er_leak, "IP3R": -ip3r, "RyR": -ryr},
        "cytosol": {
            "PM influx": (r("rxn_VSCC_World") + r("rxn_NMDAR_World") + r("rxn_PMCA_leak_World")
                          + r("rxn_NCX_leak_World") + r("Orai_flux_World")),
            "PM efflux": -(dstate("PMCA1_World") + r("rxn_PMCA_World")
                           + dstate("NCX1_World") + r("rxn_NCX_World")),
            "ER exchange": er_leak + ip3r + ryr,
            "SERCA binding": -(r("rxn_SERCA1f_World") - r("rxn_SERCA1r_World")
                               + r("rxn_SERCA2f_World") - r("rxn_SERCA2r_World")),
            "buffering": -(dstate("CaBm_World") + dstate("CaBf_World")),
            "Ca decay": -r("Ca2Null_World"),
        },
    }
    recorded = {"ER": dstate("Ca2_ER_World"), "cytosol": dstate("Ca2_World")}
    for comp, terms in flux.items():
        terms["net"] = sum(terms.values())

    # closure check on cumulative ions
    dt = np.gradient(t)
    for comp in ("ER", "cytosol"):
        moved = np.nansum(flux[comp]["net"] * dt)
        change = (ca_er if comp == "ER" else ca_all)[-1] - (ca_er if comp == "ER" else ca_all)[0]
        gross = sum(np.nansum(np.abs(v) * dt) for k, v in flux[comp].items() if k != "net")
        print(f"{comp:8s} recorded change {change:+9.0f} ions; flux sum {moved:+9.0f}; "
              f"gap {change - moved:+8.0f} ({100 * abs(change - moved) / max(gross, 1):.2f}% of gross flux)")

    # ---- rate panels: the ODE's own plotter (5x4 in, 1.2 pt, net dashed), one window = whole run
    plot_flux_rates(Path(out) / "flux_rates.png", t, flux, end=end)

    # ---- table
    cols = {"time_s": t, "Ca_cyto_uM": to_uM(ca_all, V_cyto), "Ca_spine_uM": to_uM(ca_spine, V_spine),
            "Ca_ER_uM": to_uM(ca_er, V_er)}
    for comp, prefix in (("ER", "ER"), ("cytosol", "cyto")):
        for label, v in flux[comp].items():
            cols[f"{prefix}_{label.replace(' ', '_')}_ions_s"] = v
        cols[f"{prefix}_recorded_ions_s"] = recorded[comp]
    np.savetxt(os.path.join(out, "budget.csv"), np.column_stack(list(cols.values())),
               delimiter=",", header=",".join(cols), comments="")
    print("wrote", out)


if __name__ == "__main__":
    main()
