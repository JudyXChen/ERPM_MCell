#!/usr/bin/env python3
"""Build the long-dendrite geometry from the original 1 um ideal mesh.

The dendrite shaft (axis along y) and its ER tube are lengthened by moving every
shaft vertex with |y| > Y_CUT (and below the spine base) outward by +/-EXTEND um.
Moved vertices keep their (x, z), so they stay on the original cylinder / tube
surface; the stretched faces are then split (longest-edge bisection, which keeps
each child in its parent's plane) until no edge is longer than L_MAX.

Default: shaft y in [-0.5, 0.5] -> [-2, 2]; spine, SA head/neck, PSD unchanged.

Input : tools/geometry_1um/*.py  (frozen copy of the original export; never edited)
Output: geometry/*.py, geometry/geometry_summary.json

Usage:  python3 tools/build_geometry.py [--extend 1.5] [--lmax 0.1]
"""

import argparse
import importlib.util
import json
import os
import shutil
import sys
import types

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "geometry_1um")
DST = os.path.join(os.path.dirname(HERE), "geometry")

Y_CUT = 0.36       # between the ER tube rings at |y| = 0.32 and 0.41; spine base is |y| < 0.21
# Objects to stretch: (file, object name, only move vertices with z below this)
STRETCH = [
    ("Mushroom_dendrite.py", "Mushroom_dendrite", 0.56),   # shaft top is z = 0.54
    ("SA.py", "SA", 0.2),                                   # ER tube is z < 0.1
    ("cylinder_side1.py", "cylinder_side1", 1e9),           # end slabs: whole object moves
    ("cylinder_side2.py", "cylinder_side2", 1e9),
]


# ---------------------------------------------------------------- loading
class _Obj:
    def __init__(self, **kw):
        self.__dict__.update(kw)


def _load(fname, objname):
    fake = types.ModuleType("mcell")
    fake.GeometryObject = _Obj
    fake.SurfaceRegion = _Obj
    saved = sys.modules.get("mcell")
    sys.modules["mcell"] = fake
    try:
        spec = importlib.util.spec_from_file_location("_g", os.path.join(SRC, fname))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        if saved is not None:
            sys.modules["mcell"] = saved
        else:
            del sys.modules["mcell"]
    o = getattr(mod, objname)
    regions = {r.name: list(r.wall_indices) for r in o.surface_regions}
    return np.array(o.vertex_list, float), [list(w) for w in o.wall_list], regions


# ---------------------------------------------------------------- mesh ops
def stretch(V, zmax, extend):
    V = V.copy()
    pos = (V[:, 1] > Y_CUT) & (V[:, 2] < zmax)
    neg = (V[:, 1] < -Y_CUT) & (V[:, 2] < zmax)
    V[pos, 1] += extend
    V[neg, 1] -= extend
    return V


def refine(V, F, regions, lmax):
    """Longest-edge bisection of every edge longer than lmax (conforming)."""
    V = [tuple(v) for v in V]
    F = [list(f) for f in F]
    face_regions = [set() for _ in F]
    for name, idx in regions.items():
        for i in idx:
            face_regions[i].add(name)

    def key(a, b):
        return (a, b) if a < b else (b, a)

    edge_faces = {}
    for fi, f in enumerate(F):
        for k in range(3):
            edge_faces.setdefault(key(f[k], f[(k + 1) % 3]), set()).add(fi)

    def length(e):
        a, b = np.array(V[e[0]]), np.array(V[e[1]])
        return float(np.linalg.norm(a - b))

    import heapq
    heap = [(-length(e), e) for e in edge_faces if length(e) > lmax]
    heapq.heapify(heap)
    while heap:
        _, e = heapq.heappop(heap)
        if e not in edge_faces:          # already split
            continue
        a, b = e
        m = len(V)
        V.append(tuple((np.array(V[a]) + np.array(V[b])) / 2))
        for fi in list(edge_faces.pop(e)):
            f = F[fi]
            k = next(k for k in range(3) if key(f[k], f[(k + 1) % 3]) == e)
            v0, v1, v2 = f[k], f[(k + 1) % 3], f[(k + 2) % 3]
            # remove old edges of this face from the map
            for p, q in ((v0, v1), (v1, v2), (v2, v0)):
                s = edge_faces.get(key(p, q))
                if s is not None:
                    s.discard(fi)
            new = len(F)
            F[fi] = [v0, m, v2]
            F.append([m, v1, v2])
            face_regions.append(set(face_regions[fi]))
            for fid in (fi, new):
                g = F[fid]
                for k2 in range(3):
                    ek = key(g[k2], g[(k2 + 1) % 3])
                    edge_faces.setdefault(ek, set()).add(fid)
                    if ek != key(v0, m) and ek != key(m, v1) and length(ek) > lmax:
                        heapq.heappush(heap, (-length(ek), ek))
        for half in (key(a, m), key(m, b)):
            if length(half) > lmax:
                heapq.heappush(heap, (-length(half), half))
    new_regions = {name: [i for i, rs in enumerate(face_regions) if name in rs]
                   for name in regions}
    return np.array(V), F, new_regions


def area_volume(V, F):
    F = np.array(F)
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    area = 0.5 * np.linalg.norm(np.cross(b - a, c - a), axis=1)
    vol = np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6.0
    return area, vol


def check_closed(F):
    from collections import Counter
    cnt = Counter()
    for f in F:
        for k in range(3):
            cnt[tuple(sorted((f[k], f[(k + 1) % 3])))] += 1
    bad = [e for e, n in cnt.items() if n != 2]
    return len(bad)


# ---------------------------------------------------------------- writing
def write_object(fname, name, V, F, regions):
    lines = ["import mcell as m", "", f"# ---- {name} ----",
             "# GENERATED by tools/build_geometry.py from tools/geometry_1um/ -- do not edit",
             f"{name}_vertex_list = ["]
    lines += [f"    [{float(v[0])!r}, {float(v[1])!r}, {float(v[2])!r}], " for v in V]
    lines += [f"] # {name}_vertex_list", "", f"{name}_wall_list = ["]
    lines += [f"    [{f[0]}, {f[1]}, {f[2]}], " for f in F]
    lines += [f"] # {name}_wall_list", ""]
    reg_vars = []
    for rname, idx in regions.items():
        var = f"{name}_{rname}"
        reg_vars.append(var)
        lines.append(f"{var}_wall_indices = [")
        for i in range(0, len(idx), 20):
            lines.append("    " + ", ".join(str(j) for j in idx[i:i + 20]) + ",")
        lines += [f"] #{var}_wall_indices", "",
                  f"{var} = m.SurfaceRegion(", f"    name = '{rname}',",
                  f"    wall_indices = {var}_wall_indices", ")", ""]
    lines += [f"{name} = m.GeometryObject(", f"    name = '{name}',",
              f"    vertex_list = {name}_vertex_list",
              f"    , wall_list = {name}_wall_list",
              f"    , surface_regions = [{', '.join(reg_vars)}]", ")",
              f"# ^^^^ {name} ^^^^", ""]
    with open(os.path.join(DST, fname), "w") as fh:
        fh.write("\n".join(lines))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--extend", type=float, default=1.5,
                    help="um added to each side of the shaft (default 1.5: |y| 0.5 -> 2)")
    ap.add_argument("--lmax", type=float, default=0.1, help="max edge length after refinement (um)")
    args = ap.parse_args()

    # unchanged objects: copy as-is
    stretched = {s[0] for s in STRETCH}
    for f in os.listdir(SRC):
        if f.endswith(".py") and f not in stretched:
            shutil.copy(os.path.join(SRC, f), os.path.join(DST, f))

    summary = {"extend_um": args.extend, "lmax_um": args.lmax, "y_cut_um": Y_CUT, "objects": {}}
    for fname, name, zmax in STRETCH:
        V, F, regions = _load(fname, name)
        V = stretch(V, zmax, args.extend)
        V, F, regions = refine(V, F, regions, args.lmax)
        if name == "Mushroom_dendrite":
            # membrane = spine (head+neck) + shaft lateral surface; caps are cut surfaces, not membrane
            pm = sorted(set(regions["spine"]) | set(regions["cylinder_receptors"]))
            psd = set(regions["PSD"])
            regions["PM"] = pm
            regions["PM_noPSD"] = [i for i in pm if i not in psd]
            # perisynaptic membrane: spine head + neck without the PSD (mGluR placement, as the ODE spine)
            regions["spine_noPSD"] = [i for i in regions["spine"] if i not in psd]
        open_edges = check_closed(F)
        assert open_edges == 0, f"{name}: {open_edges} non-manifold edges after refinement"
        write_object(fname, name, V, F, regions)
        area, vol = area_volume(V, F)
        summary["objects"][name] = {
            "n_vertices": len(V), "n_walls": len(F),
            "area_um2": float(area.sum()), "volume_um3": float(vol),
            "y_range": [float(V[:, 1].min()), float(V[:, 1].max())],
            "regions_area_um2": {r: float(area[idx].sum()) for r, idx in regions.items()},
        }
        print(f"{name:20s} V={len(V):6d} F={len(F):6d} area={area.sum():8.3f} vol={vol:.4f} "
              f"y=[{V[:,1].min():.3f},{V[:,1].max():.3f}]")

    with open(os.path.join(DST, "geometry_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=2)
    print("wrote", os.path.join(DST, "geometry_summary.json"))


if __name__ == "__main__":
    main()
