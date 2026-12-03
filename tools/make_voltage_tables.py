#!/usr/bin/env python3
"""Regenerate the 12 voltage-driven rate tables in parameters.py from a membrane-voltage trace V_m(t).

MCell has no membrane voltage; VSCC gating, VSCC flux, NMDAR Mg block and NMDAR flux
are rate-vs-time tables. This script rewrites all 12 from one V_m(t):

  --stimulus original (default)  MCell's own EPSP + bAP (bAP peak +3.2 mV at 13.2 ms), from
                                 tools/v_original.csv (the published SpineApparatus tables end at
                                 50 ms). Past 50 ms V relaxes from its last value to rest with the
                                 time constant fitted to its last 15 ms (~23 ms), so long runs do not
                                 hold V at -57 mV.
  --stimulus ode                 ERPM model/stimulus.voltage(): EPSP at release, bAP 2 ms later
                                 (peak -19.7 mV).

Formulas (V in mV; identical to ERPM vscc.py / nmdar.py):
    vscc_{i}_forward_scaled   alpha_V_i * exp( V/V_const_i)
    vscc_{i}_reverse_scaled   beta_V_i  * exp(-V/V_const_i)
    k_B_rate                  1200  * exp(-V/17)              NMDAR Mg block
    k_U_rate                  10800 * exp( V/47)              NMDAR Mg unblock
    nmdar_rate_scaled         |gamma_N*(V - V_r_N)/(2 e)|     ions/s per open NMDAR
    vscc_rate_scaled          MCell's single-channel VSCC flux, looked up by V from
                              tools/vscc_flux_vs_V.csv (a function of V only in the original
                              tables; the ERPM GHK formula is 7-60x larger and is not used).
With --stimulus original these reproduce the published tables exactly on their time points (the
published NMDAR table used e = 1.6e-19 C, so that value is used in this mode).

The Orai flux table is not written here: parameters.py derives it from vscc_1_forward_scaled, so
Orai always sees the same V_m(t) as the VSCCs.

Usage (erpm conda env): python tools/make_voltage_tables.py [--stimulus original|ode] [--end 0.3]
"""

import argparse
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(os.path.dirname(ROOT), "ERPM"))

LOOKUP = os.path.join(HERE, "vscc_flux_vs_V.csv")
V_ORIGINAL = os.path.join(HERE, "v_original.csv")
PARAMS = os.path.join(ROOT, "parameters.py")
NAMES = (["vscc_rate_scaled"] + [f"vscc_{i}_forward_scaled" for i in range(1, 5)]
         + ["k_B_rate", "nmdar_rate_scaled"] + [f"vscc_{i}_reverse_scaled" for i in range(1, 5)]
         + ["k_U_rate"])
E_CELLBLENDER = 1.6e-19   # elementary charge used in the published NMDAR table


def read_table(src, name):
    m = re.search(rf"^{name} = \[\n(.*?)\n\] # {name}$", src, re.S | re.M)
    assert m, f"table {name} not found in parameters.py"
    return np.array(eval("[" + m.group(1) + "]"), float)


def write_table(src, name, t, v):
    body = ",\n".join(f"  [{ti!r}, {vi!r}]" for ti, vi in zip(t.tolist(), v.tolist()))
    new, n = re.subn(rf"^{name} = \[\n.*?\n\] # {name}$", lambda _: f"{name} = [\n{body}\n] # {name}",
                     src, flags=re.S | re.M)
    assert n == 1, name
    return new


def original_voltage(end):
    """MCell's published V(t), extended past its last point by exponential relaxation to rest."""
    d = np.loadtxt(V_ORIGINAL, delimiter=",")
    t, V = d[:, 0], d[:, 1]
    v_rest, t_end, v_end = V[0], t[-1], V[-1]
    tail = t >= t_end - 15e-3                         # fit V = v_rest + A exp(-t/tau) on the last 15 ms
    slope, _ = np.polyfit(t[tail], np.log(V[tail] - v_rest), 1)
    tau = -1.0 / slope
    t_ext = np.round(np.arange(t_end + 1e-4, end + 1e-12, 1e-4), 9)
    V_ext = v_rest + (v_end - v_rest) * np.exp(-(t_ext - t_end) / tau)
    print(f"original V(t): rest {v_rest:.2f} mV, {v_end:.2f} mV at {t_end*1e3:.2f} ms, "
          f"extended to {end*1e3:.0f} ms with tau {tau*1e3:.1f} ms (V there {V_ext[-1]:.2f} mV)")
    return np.concatenate([[0.0], t, t_ext]), np.concatenate([[v_rest], V, V_ext])


def ode_voltage(end):
    import sympy as sym
    from model import stimulus
    t = np.unique(np.concatenate([np.arange(0, 5e-3, 1e-5), np.arange(5e-3, 50e-3, 2.5e-5),
                                  np.arange(50e-3, end + 1e-12, 1e-4), [2e-3]]))
    t = np.round(t, 9)
    ts = sym.Symbol("t")
    return t, np.array([float(stimulus.voltage().subs(ts, x)) for x in t])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--stimulus", choices=("original", "ode"), default="original")
    ap.add_argument("--end", type=float, default=0.3, help="last table time (s); rates hold after it")
    args = ap.parse_args()

    from model.parameters import default_parameters
    p = default_parameters()
    lk = np.loadtxt(LOOKUP, delimiter=",")
    t, V = (original_voltage if args.stimulus == "original" else ode_voltage)(args.end)
    if V.min() < lk[0, 0] - 1e-6 or V.max() > lk[-1, 0] + 1e-6:
        sys.exit(f"V {V.min():.1f}..{V.max():.1f} mV outside the VSCC flux lookup range")
    e = E_CELLBLENDER if args.stimulus == "original" else p.q_e

    tables = {"vscc_rate_scaled": np.interp(V, lk[:, 0], lk[:, 1]),
              "k_B_rate": 1200.0 * np.exp(-V / 17.0),
              "k_U_rate": 10800.0 * np.exp(V / 47.0),
              # |.|: above the NMDAR reversal (+3 mV) the published table keeps the magnitude
              # (MCell rates cannot be negative); only V within 0.2 mV of the bAP peak, ~2e3 ions/s
              "nmdar_rate_scaled": np.abs(p.gamma_N * (V - p.V_r_N) / (2.0 * e))}
    for i in range(1, 5):
        a, b, c = (getattr(p, f"{k}_{i}") for k in ("alpha_V", "beta_V", "V_const"))
        tables[f"vscc_{i}_forward_scaled"] = a * np.exp(V / c)
        tables[f"vscc_{i}_reverse_scaled"] = b * np.exp(-V / c)

    src = open(PARAMS).read()
    for name in NAMES:
        src = write_table(src, name, t, tables[name])
    open(PARAMS, "w").write(src)
    k = np.argmax(V)
    print(f"wrote {len(NAMES)} tables x {len(t)} points ({args.stimulus} stimulus) to {PARAMS}: "
          f"peak {V[k]:.1f} mV at {t[k] * 1e3:.2f} ms")


if __name__ == "__main__":
    main()
