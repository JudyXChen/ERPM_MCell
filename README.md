# ERPM_MCell

MCell 4.1 model of a mushroom spine on a 4 µm dendrite (y = −2…2 µm) with ER/spine apparatus, matched to
the ERPM ODE model (`../ERPM`): RyR, IP3R, mGluR–Gq–PLC–IP3, SERCA, PMCA/NCX, VSCC, NMDAR/AMPAR and SOCE
(STIM senses local ER Ca and gates Orai). Stimulus: 1000 glutamate at t = 0 above the PSD, plus V_m(t)
(EPSP + bAP) driving VSCC, NMDAR and Orai through rate tables.

## Files

```text
model/ideal_geom/
  tube_ER/soce_on.blend     tubular ER along the shaft + spine apparatus; SOCE on
  tube_ER/soce_off.blend    control: SOCE_on = 0, otherwise identical
  ladder_ER/soce_on.blend   tube_ER/soce_on + ER rungs to PM contact sites every 1 µm (below)
  <scene>_files/mcell/output_data/   exported by CellBlender from the .blend
    Scene.data_model.json   whole scene as text (File > Import > CellBlender Model and Geometry)
    model.py                driver: python model.py -seed N
    parameters.py, model.bngl         named parameters, rate tables, molecules, rules
    subsystem.py, instantiation.py, observables.py, shared.py, geometry/
    customization.py, soce.py         run options and the SOCE simulation loop
run_seeds.sh                run one scene for N seeds
run_server.sh               long runs on a Linux server (tmux / nohup)
```

**Editing a scene.** Open the `.blend` in Blender 4.4 with CellBlender, edit it, save, then Export (or
Run). Export rewrites `output_data/` byte-identically for the same scene, so `git status` shows only
real changes. Edit `soce.py` and `customization.py` in Blender's Text Editor. Copies edited in
`output_data/` are overwritten. For a new condition, Save As in the right folder before exporting.

**SOCE parameters:**
- `SOCE_on`: 1 = on, 0 = off.
- `SOCE_sense_global`: 0 = local STIM, 1 = whole ER.
- `SOCE_sense_dt`: sensing window, 1e-3 s.
- `SOCE_sense_radius`: 0 = sqrt(2 D_Ca2_ER dt) = 0.66 µm.

### Ladder ER

`ladder_ER/soce_on` is `tube_ER/soce_on` with one change, the ER mesh (`SA`):
- The tube (r 67 nm) and the spine apparatus are unchanged.
- Rungs (r 30 nm) rise from the top of the tube to contact pads, 200 nm across and 30 nm thick.
- Each pad's top follows the shaft PM at a 20 nm gap.
- The sites are at y = ±0.5, ±1.5 µm (d_junction = 1 µm), with the spine halfway between two of them.

| ER | area | volume | new regions |
|---|---|---|---|
| tube_ER | 2.539 µm² | 0.0942 µm³ | – |
| ladder_ER | 3.149 µm² | 0.1025 µm³ | `SA_contact` (pad faces facing the PM), `SA_junction` (rungs + pads) |

Densities are those of tube_ER, so SERCA, RyR and IP3R also cover the rungs and pads. `V_cyto_um3` and
`k_R15` are re-balanced for the cytosol volume.

## Run

```bash
./run_seeds.sh -n 3 -t 35 -j 3                                             # tube_ER/soce_on, seeds 1-3, 35 ms
./run_seeds.sh -m model/ideal_geom/ladder_ER/soce_on.blend -n 3 -o ladder  # another scene
./run_server.sh NAME NSEEDS [J] [SCENE]                                    # server, 2 s, stops at 50 ms if no RyR opened
```

**`run_seeds.sh` options:**

| Option | Meaning | Default |
|---|---|---|
| `-m` | scene | `tube_ER/soce_on` |
| `-n N` or `-s "1 5 9"` | seeds | – |
| `-t MS` | simulated time | 100 ms |
| `-j J` | seeds in parallel | – |
| `-o NAME` | output folder `runs/NAME` | – |
| `-d DT` | time step (do not go coarser) | 1e-7 |
| `-c MS` | stop if no RyR has opened by MS | – |
| `-P` | no plots | – |

**Environment:** `PY` and `MCELL_PATH` (MCell Python and install), `MCELL_PROGRESS_MS` (10),
`MCELL_SNAP_MS` (5).

- **Runtime:** about 7 min wall time per simulated ms per seed.
- **Stopping:** `touch runs/NAME/STOP_<seed>` (or `STOP` for all) ends a seed cleanly at its next 1 ms.

## Notes

- **Seeds and older runs:** seeds do not reproduce runs made before the scenes (Dec 2026). The rule order
  changed, so the random stream differs. The model is the same: checked against commit 02066ec at
  t = 0.
- **Molecule placement:** a release site that cannot place all its molecules stops the run.
- **Orai channels:** each channel has its own state (`Orai(id~k)`), rule pair and release site. Changing
  `N_Orai` alone is not enough.
- **Exporting:** export from a freshly opened `.blend`, otherwise CellBlender may add a `sim_engines`
  block with local paths.
