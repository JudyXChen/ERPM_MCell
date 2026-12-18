# SOCE: STIM sensing as a local boundary condition on the Orai channels.
#
# This file is a CellBlender internal text (Scripting > MCell4 Scripts), exported next to
# customization.py, which calls run() below in place of model.run_iterations.
#
# The SOCE reactions are part of the scene like every other pathway:
#   Orai(id~k, s~C~O) and one gate rule pair per channel
#       rxn_Orai_open_k:  Orai(id~k,s~C) -> Orai(id~k,s~O)   k_open,k  = f_k / tau_STIM1
#       rxn_Orai_close_k: Orai(id~k,s~O) -> Orai(id~k,s~C)   k_close,k = (1 - f_k) / tau_STIM1
#   with f = 1 / (1 + (Ca_ER / K_STIM1)^4); the scene's rates are the t = 0 values
#   (SOCE_on * k_Orai_open0, k_Orai_close0).
#   rxn_Orai_flux: Orai(s~O) -> Orai(s~O) + Ca2@IN, a rate table vs time (V_m-driven)
#   one release site per channel (Release_Site_Orai_k), at a random non-PSD PM position, gate closed
#   counts Orai_open_World, Orai_flux_World
#
# This file is the STIM part, which BNGL cannot express: every sensing window dt_w it counts the
# ER Ca ions near each channel's STIM point and sets that channel's two gate rates. The mean
# open fraction then follows the ODE gate dP/dt = (f - P) / tau exactly (ERPM soce.py).
#
# Where STIM is and what it sees: STIM sits on the ER at the vertex nearest its Orai. In one
# window, luminal Ca reaches it from about l = sqrt(2 D_ER dt_w) away (1D diffusion along the ER
# tube); dt_w = 1 ms and D_ER = 220 um^2/s give l = 0.66 um. The sensed concentration is the
# number of Ca2_ER ions within l of the STIM point divided by the ER volume inside that ball
# (computed once, by Monte Carlo against the ER mesh).
#
# Settings are named parameters of the scene (CellBlender Model Parameters):
#   SOCE_on             1, or 0 for the control: Orai stay closed (scene soce_off)
#   SOCE_sense_global   0 = local sensing; 1 = whole-ER concentration for every channel (ODE-like)
#   SOCE_sense_dt       sensing window (s, default 1e-3); sets the update period and l
#   SOCE_sense_radius   l (um); 0 = sqrt(2 D_Ca2_ER SOCE_sense_dt)
#
# Output (react_data/seed_N/): soce_sites.json (channel and STIM positions, sensing volumes),
# soce_sensor.csv (sensed Ca_ER and f per channel, every window).

import json
import math
import os

import numpy as np
import mcell as m

import parameters as P

# ---- settings ----

ENABLED = P.SOCE_on != 0
SENSE = 'global' if P.SOCE_sense_global else 'local'
SENSE_DT = float(P.SOCE_sense_dt)
D_ER_UM2_S = P.D_Ca2_ER * 1e8       # Ca2_ER diffusion constant, cm^2/s -> um^2/s
SENSE_RADIUS = float(P.SOCE_sense_radius) or math.sqrt(2.0 * D_ER_UM2_S * SENSE_DT)
MOLECULES_TO_M = 1.0 / (P.N_A * 1e-15)  # ions per um^3 -> mol/L


def gate_f(ca_er_molar):
    """Steady-state open probability of the STIM-Orai gate at luminal Ca ca_er_molar."""
    return 1.0 / (1.0 + (ca_er_molar / P.K_STIM1) ** 4)


# ---- ER mesh geometry: volume of ER inside a ball ----

def inside_mesh(points, V, F):
    """True for points inside the closed mesh (V, F); ray-parity test along +x."""
    lo, hi = points.min(0), points.max(0)
    tri = V[F]
    keep = ((tri[:, :, 1].max(1) >= lo[1]) & (tri[:, :, 1].min(1) <= hi[1]) &
            (tri[:, :, 2].max(1) >= lo[2]) & (tri[:, :, 2].min(1) <= hi[2]) &
            (tri[:, :, 0].max(1) >= lo[0]))
    A, B, C = tri[keep, 0], tri[keep, 1], tri[keep, 2]
    det = (B[:, 1] - A[:, 1]) * (C[:, 2] - A[:, 2]) - (C[:, 1] - A[:, 1]) * (B[:, 2] - A[:, 2])
    ok = np.abs(det) > 1e-14
    A, B, C, det = A[ok], B[ok], C[ok], det[ok]
    inside = np.zeros(len(points), bool)
    for s in range(0, len(points), 2000):
        p = points[s:s + 2000, None, :]
        py, pz = p[..., 1] - A[:, 1], p[..., 2] - A[:, 2]
        l1 = (py * (C[:, 2] - A[:, 2]) - pz * (C[:, 1] - A[:, 1])) / det
        l2 = ((B[:, 1] - A[:, 1]) * pz - (B[:, 2] - A[:, 2]) * py) / det
        hit = (l1 >= 0) & (l2 >= 0) & (l1 + l2 <= 1)
        hit &= A[:, 0] + l1 * (B[:, 0] - A[:, 0]) + l2 * (C[:, 0] - A[:, 0]) > p[..., 0]
        inside[s:s + 2000] = hit.sum(1) % 2 == 1
    return inside


def er_volume_in_ball(center, radius, V, F, rng, n=20000):
    """ER volume (um^3) within radius of center, by Monte Carlo."""
    near = V[np.linalg.norm(V - center, axis=1) <= radius + 0.1]
    lo = np.maximum(near.min(0) - 0.01, center - radius)
    hi = np.minimum(near.max(0) + 0.01, center + radius)
    pts = lo + rng.random((n, 3)) * (hi - lo)
    ok = np.linalg.norm(pts - center, axis=1) <= radius
    ok[ok] = inside_mesh(pts[ok], V, F)
    return float(np.prod(hi - lo) * ok.mean())


# ---- the STIM sensor ----

class StimSensor:
    """Finds each Orai channel and its STIM point, then sets its gate rates from local ER Ca."""

    def __init__(self, model):
        import geometry as G
        self.out = './react_data/seed_' + str(P.SEED).zfill(5) + '/'
        self.n = int(P.N_Orai)
        self.rules_open = [model.find_reaction_rule('rxn_Orai_open_%d' % k) for k in range(self.n)]
        self.rules_close = [model.find_reaction_rule('rxn_Orai_close_%d' % k) for k in range(self.n)]

        # channel positions (released during iteration 0), indexed by the id component
        orai_xyz = np.zeros((self.n, 3))
        for mid in model.get_molecule_ids(pattern = m.Complex('Orai')):
            mol = model.get_molecule(mid)
            k = int(model.get_species_name(mol.species_id).split('id~')[1].split(',')[0])
            orai_xyz[k] = list(mol.pos3d)

        # STIM point = nearest ER vertex; ER volume inside its sensing ball
        V_er = np.array(G.SA.vertex_list, float)
        F_er = np.array(G.SA.wall_list)
        nearest = np.linalg.norm(V_er[None, :, :] - orai_xyz[:, None, :], axis = 2).argmin(1)
        self.stim_xyz = V_er[nearest]
        rng = np.random.default_rng(7)
        self.sense_vol = np.array([er_volume_in_ball(c, SENSE_RADIUS, V_er, F_er, rng)
                                   for c in self.stim_xyz])
        a, b, c = V_er[F_er[:, 0]], V_er[F_er[:, 1]], V_er[F_er[:, 2]]
        self.er_vol = float(np.einsum('ij,ij->i', a, np.cross(b, c)).sum() / 6.0)
        self.log = []

        os.makedirs(self.out, exist_ok = True)
        with open(self.out + 'soce_sites.json', 'w') as fh:
            json.dump({'sense': SENSE, 'dt_w_s': SENSE_DT, 'radius_um': SENSE_RADIUS,
                       'V_ER_um3': self.er_vol, 'orai_xyz_um': orai_xyz.tolist(),
                       'stim_xyz_um': self.stim_xyz.tolist(),
                       'sense_volume_um3': self.sense_vol.tolist()}, fh, indent = 1)
        print('SOCE: %d Orai; sensing=%s, window %g s, radius %.3f um; sensing volumes %.4f-%.4f um^3 '
              '(whole ER %.4f); STIM-Orai distance %.3f um mean'
              % (self.n, SENSE, SENSE_DT, SENSE_RADIUS, self.sense_vol.min(), self.sense_vol.max(),
                 self.er_vol, np.linalg.norm(orai_xyz - self.stim_xyz, axis = 1).mean()))

    def sense(self, model):
        """ER Ca (M) seen by each channel's STIM, and the whole-ER concentration."""
        xyz = []
        for mid in model.get_molecule_ids(pattern = m.Complex('Ca2_ER')):
            mol = model.get_molecule(mid)   # keep the reference: pos3d of a temporary reads back empty
            xyz.append(list(mol.pos3d))
        xyz = np.array(xyz).reshape(-1, 3)
        whole_er = len(xyz) * MOLECULES_TO_M / self.er_vol
        if SENSE == 'global':
            return np.full(self.n, whole_er), whole_er
        dist = np.linalg.norm(xyz[:, None, :] - self.stim_xyz[None, :, :], axis = 2)
        return (dist <= SENSE_RADIUS).sum(0) * MOLECULES_TO_M / self.sense_vol, whole_er

    def update(self, model, t):
        ca_er, whole_er = self.sense(model)
        f = gate_f(ca_er)
        for k in range(self.n):
            self.rules_open[k].fwd_rate = f[k] / P.tau_STIM1
            self.rules_close[k].fwd_rate = (1.0 - f[k]) / P.tau_STIM1
        self.log.append([t, whole_er] + ca_er.tolist() + f.tolist())

    def write_log(self):
        header = (['t', 'Ca_ER_global'] + ['Ca_ER_%d' % k for k in range(self.n)]
                  + ['f_%d' % k for k in range(self.n)])
        np.savetxt(self.out + 'soce_sensor.csv', np.array(self.log), delimiter = ',',
                   header = ','.join(header), comments = '')


# ---- run loop (replaces model.run_iterations) ----
#
# Environment switches for long runs:
#   MCELL_RYR_CHECK_MS=50   stop at 50 ms if fewer than MCELL_RYR_CHECK_MIN (default 1) RyR openings
#                           (cumulative C -> O and CI -> OI, count RyR_opening_World) have happened.
#                           Without an opening the ER stays near rest and there is no recovery to
#                           follow. 50 ms: in the ODE (1000 glutamate) the open RyR count peaks at 31 ms
#                           and 99% of openings occur by 50 ms. 0 (default) = no check.
#                           A stopped seed writes react_data/seed_N/STOPPED_no_RyR.txt.
#   MCELL_PROGRESS_MS=10    print t, open RyR, RyR openings, ER and cytosol Ca ions every 10 ms (log).
# Stopping by hand: create a file STOP_<seed> (one seed) or STOP (all seeds) in the run directory. The
# seed ends at its next chunk (<= 1 ms) and writes its counts normally; killing the process instead can
# lose buffered count output.

#   MCELL_SNAP_MS=5         every 5 ms (and at t = 0) save the position of every free Ca2 and Ca2_ER
#                           ion to react_data/seed_N/snapshots/t_<ms>.npz (float16 x, y, z in um; about
#                           60-100 KB a frame, ~30 MB per seed for 2 s). For spatial profiles along the
#                           dendrite (tools/plot_profile.py). 0 = off.

RYR_CHECK_MS = float(os.environ.get('MCELL_RYR_CHECK_MS', '0'))
RYR_CHECK_MIN = float(os.environ.get('MCELL_RYR_CHECK_MIN', '1'))
PROGRESS_MS = float(os.environ.get('MCELL_PROGRESS_MS', '10'))
SNAP_MS = float(os.environ.get('MCELL_SNAP_MS', '5'))
SNAP_SPECIES = ('Ca2', 'Ca2_ER')


def _count(model, name):
    return model.find_count(name).get_current_value()


def _positions(model, species):
    xyz = []
    for mid in model.get_molecule_ids(pattern = m.Complex(species)):
        mol = model.get_molecule(mid)   # keep the reference: pos3d of a temporary reads back empty
        xyz.append(list(mol.pos3d))
    return np.array(xyz, np.float32).reshape(-1, 3)


def _snapshot(model, t):
    """Positions (um) of every free Ca2 and Ca2_ER ion at time t (s)."""
    out = './react_data/seed_' + str(P.SEED).zfill(5) + '/snapshots/'
    os.makedirs(out, exist_ok=True)
    arrays = {sp: _positions(model, sp).astype(np.float16) for sp in SNAP_SPECIES}   # pos3d is in um
    np.savez_compressed(out + 't_%09.3f.npz' % (t * 1e3), t = t, **arrays)


def _stop(reason, t):
    out = './react_data/seed_' + str(P.SEED).zfill(5) + '/'
    os.makedirs(out, exist_ok=True)
    with open(out + 'STOPPED_' + reason + '.txt', 'w') as fh:
        fh.write('stopped at %.6f s (%s)\n' % (t, reason))
    print('stopping at %.1f ms: %s' % (t * 1e3, reason), flush=True)


def run(model, iterations, time_step):
    """Run the simulation in chunks: update the Orai gates from the STIM sensor every SENSE_DT
    (SOCE on), check for RyR openings at RYR_CHECK_MS, print progress, honour STOP files."""
    if not ENABLED:
        for k in range(int(P.N_Orai)):
            model.find_reaction_rule('rxn_Orai_open_%d' % k).fwd_rate = 0.0
        print('SOCE: disabled (SOCE_on = 0), Orai stay closed')

    def its(ms):
        return int(round(ms * 1e-3 / time_step)) if ms > 0 else 0
    check_it, prog_it = its(RYR_CHECK_MS), its(PROGRESS_MS)
    checked = check_it <= 0 or check_it >= iterations
    next_prog = prog_it
    stop_files = ('STOP', 'STOP_%d' % P.SEED)
    snap_it = its(SNAP_MS)

    model.run_iterations(1)          # release sites fire during iteration 0
    sensor = StimSensor(model) if ENABLED else None
    if snap_it:
        _snapshot(model, 0.0)
        print('Ca snapshots every %g ms in react_data/seed_%05d/snapshots/' % (SNAP_MS, P.SEED), flush=True)
    chunk = max(1, int(round(SENSE_DT / time_step)))
    done = 1
    next_sense = 1                   # sensor updates at iterations 1, 1 + chunk, ... (as before)
    next_snap = snap_it if snap_it else iterations + 1
    while done < iterations:
        if sensor and done >= next_sense:
            sensor.update(model, done * time_step)
            next_sense += chunk
            if len(sensor.log) % 10 == 0:
                sensor.write_log()
        n = min(chunk, iterations - done, next_sense - done if sensor else chunk, next_snap - done)
        if not checked:
            n = min(n, check_it - done)
        model.run_iterations(n)
        done += n
        t = done * time_step
        if done >= next_snap:
            _snapshot(model, t)
            next_snap += snap_it
        if prog_it and done >= next_prog:
            next_prog += prog_it
            print('t %.1f ms  RyR_O %d  RyR openings %d  Ca_ER %d  Ca_cyt %d' % (
                t * 1e3, _count(model, 'RyR_O_World'), _count(model, 'RyR_opening_World'),
                _count(model, 'Ca2_ER_SA'), _count(model, 'Ca2_World')), flush=True)
        if not checked and done >= check_it:
            checked = True
            nopen = _count(model, 'RyR_opening_World')
            print('RyR check at %.1f ms: %d openings (need %d)' % (t * 1e3, nopen, RYR_CHECK_MIN), flush=True)
            if nopen < RYR_CHECK_MIN:
                _stop('no_RyR', t)
                break
        if any(os.path.exists(f) for f in stop_files):
            _stop('by_hand', t)
            break
    if sensor:
        sensor.write_log()
