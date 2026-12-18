# ERPM_MCell

MCell 4.1 model of a mushroom spine on a 4 µm dendrite (y = −2…2 µm) with ER/spine apparatus, matched to
the ERPM ODE model (`../ERPM`): RyR, IP3R, mGluR–Gq–PLC–IP3, and SOCE (STIM sensing as a local ER-Ca
boundary condition on Orai).

Each model condition is a standard CellBlender scene (as in SpineApparatus and SpontaneousNMDAR): open its
`.blend` in CellBlender, change it, and Export or Run to rewrite exactly the files tracked in Git.

```text
model/
  ideal_geom/                       idealized mushroom spine + 4 um dendrite
    tube_ER/                        tubular ER / spine apparatus through the neck into the shaft
      soce_on.blend                 SOCE on: STIM senses ER Ca, Orai gates follow (soce.py)
      soce_on_files/mcell/output_data/
      soce_off.blend                control: Orai stay closed (SOCE_on = 0); otherwise identical
      soce_off_files/mcell/output_data/
    ladder_ER/                      same as tube_ER, but the dendritic ER is a ladder: rungs to ER-PM contact sites
      soce_on.blend                 SOCE on (built from tube_ER/soce_on by tools/build_ladder_er.py)
      soce_on_files/mcell/output_data/
run_seeds.sh                        run one scene for N seeds into runs/NAME/ and plot
run_server.sh                       long (2 s) runs on a Linux server, detached (tmux / nohup)
tools/                              (not in Git) export scenes headless, update them from ../ERPM, plots
```

Both scenes: 1000 glutamate released at t = 0 above the PSD, and V_m(t) from SpineApparatus (EPSP +
bAP) driving VSCC, NMDAR and Orai through rate tables; 100 ms at 1e-7 s unless `run_seeds.sh -t` says
otherwise. They differ only in the parameter `SOCE_on`.

## Ladder ER

`ladder_ER/soce_on` is `tube_ER/soce_on` with ER-PM contact sites on the dendritic ER. The ER tube
(r 67 nm along the shaft) and the spine apparatus are unchanged. From the top of the tube, rungs (ER
tubules, r 30 nm) rise to contact pads under the shaft PM. Each pad is 200 nm across and 30 nm thick, its
top follows the shaft at a 20 nm ER-PM gap (18-20 nm on the faceted PM mesh). The sites are at
y = ±0.5, ±1.5 µm (d_junction = 1 µm), so the spine (y = 0) is halfway between two of them.

| ER (object `SA`) | tube_ER | ladder_ER |
|---|---|---|
| area | 2.539 µm² | 3.149 µm² |
| volume | 0.0942 µm³ | 0.1025 µm³ |
| new regions | – | `SA_contact` (PM-facing pad faces, 4 × 0.031 µm²), `SA_junction` (rungs + pads, 0.621 µm²) |

Every other region (`SA_Spine_SA`, `SA_head`, `SA_neck`, `SA_low_neck`) is unchanged. Everything else
is copied from tube_ER/soce_on: densities on `SA` / `SA - SA_Spine_SA` (so SERCA, RyR and IP3R also
sit on the rungs and pads), Orai on `PM_noPSD`, counts, SOCE. The exceptions are `V_cyto_um3` and
`k_R15`, which are re-balanced for the smaller cytosol as `tools/ode_to_mcell.py` would do. Rebuild,
or change the spacing (sites at ±d/2, ±3d/2, ... within the 4 µm dendrite), with
`python3 tools/build_ladder_er.py [--spacing 1.0]`. Pad and rung sizes are set in `GEOM` in the script.
Run it with `./run_seeds.sh -m model/ideal_geom/ladder_ER/soce_on.blend ...`, and view it with
`tools/blender_view.py -- --scene model/ideal_geom/ladder_ER/soce_on.blend` (contacts pink, rungs green).

## One scene

```text
soce_on.blend                              the CellBlender scene: edit the model here
soce_on_files/mcell/output_data/           what CellBlender writes when the scene is exported or run
  Scene.data_model.json                    the whole scene as text (CellBlender can import it)
  model.py                                 driver: python model.py -seed N
  parameters.py                            seed, timestep, iterations, named parameters, rate tables vs time
  model.bngl                               named parameters, molecule types, reaction rules
  subsystem.py                             surface classes, diffusion constants, rules with rate tables
  instantiation.py                         meshes, surface regions and release sites
  observables.py                           counts (react_data/)
  customization.py                         run options (-seed, MCELL_ITERATIONS / MCELL_TIME_STEP); runs soce.run
  soce.py                                  the simulation loop: STIM sensing sets each Orai's gate rates
  shared.py                                CellBlender's standard hook module
  geometry/                                dendrite + spine (regions PSD, head, neck, PM_noPSD, ...), ER (SA),
                                           and the helper meshes
```

Everything in `output_data/` is written by CellBlender; Git tracks all of it except `react_data/`,
`viz_data/` and `Scene.main.mdl` (and `*.blend1` backups). Exporting a scene again gives byte-identical
files, so `git status` shows only what an edit really changed.

`customization.py` and `soce.py` are CellBlender internal texts listed under Scripting → MCell4
Scripts. On export CellBlender writes each of them unchanged to `output_data/` (instead of its blank
`customization.py` template). Edit them in Blender's Text Editor inside the `.blend`, not in
`output_data/`: the next export overwrites that copy.

Values are named in one place (CellBlender's Model Parameters panel, written to `model.bngl`), and
rules, release sites and diffusion constants refer to them by name: `k_AB`, `RyR_density`,
`PLC_density * (1 - PLC_Ca_fraction)`, `D_Ca2`, `n_glu`, `N_Orai`, ... The parameter descriptions carry
the notes that used to be comments in the hand-edited files (sources, units, history).

SOCE parameters (read by `soce.py`):

| Parameter | Meaning | soce_on / soce_off |
|---|---|---|
| `SOCE_on` | 1 = SOCE; 0 = Orai open rate 0 and no STIM sensor | 1 / 0 |
| `SOCE_sense_global` | 0 = each STIM reads the ER Ca near it; 1 = whole-ER Ca for every channel (ODE-like) | 0 |
| `SOCE_sense_dt` | sensing window and gate update period (s) | 1e-3 |
| `SOCE_sense_radius` | sensing radius (µm); 0 = sqrt(2 D_Ca2_ER SOCE_sense_dt) = 0.66 µm | 0 |

## Change a scene in CellBlender

1. Open `<scene>.blend` in Blender 4.4 with CellBlender (or start a new scene, File → Import →
   CellBlender Model and Geometry (JSON), choose `<scene>_files/mcell/output_data/Scene.data_model.json`,
   and File → Save As `<scene>.blend` in the same folder).
2. Edit: parameters, molecules, reactions, release sites, surface regions, counts; `soce.py` and
   `customization.py` in the Text Editor.
3. Save, then in the Run Simulation panel ("MCell Local") press Export (shown when Preferences →
   Decouple Export and Run is on) or Run. CellBlender rewrites `<scene>_files/mcell/output_data/`; Run
   also simulates there (its `react_data/` is not tracked).

For a new condition, Save As a new name in the folder where it belongs (for example
`model/ideal_geom/tube_ER/soce_on_global.blend` with `SOCE_sense_global` 1) before exporting.
Without the Blender window:

```bash
python3 tools/scenes.py export [SCENE.blend ...]                    # all scenes if none given
python3 tools/scenes.py new Scene.data_model.json model/.../NEW.blend
```

## Inputs generated from ../ERPM

The scenes are the source of the model. Two tools update them from the ODE model; each edits the
scene's exported data model, then rebuilds the `.blend` from it and exports it (`tools/scene_dm.py`).
Export a scene in CellBlender before running them: edits saved in a `.blend` but not exported are lost.

```bash
conda activate erpm
python tools/ode_to_mcell.py --dry-run          # what would change, every scene
python tools/ode_to_mcell.py [SCENE.blend ...]  # ODE-derived named parameters (rates, densities, SOCE),
                                                # Orai channels if N_Orai changes, Orai flux table
python tools/make_voltage_tables.py --end 2.0   # the 12 V_m-driven rate tables (+ Orai flux) from
                                                # tools/v_original.csv; --stimulus ode for the ODE's V_m(t)
```

`make_voltage_tables.py --end 2.0` reproduces the current tables exactly. `ode_to_mcell.py` reads areas
and volumes from the scene's meshes (it used `geometry/geometry_summary.json` before); it would update
`A_PM_noPSD_um2`, `V_cyto_um3` and `k_R15` by about 1e-8 (relative), because Blender stores vertices as
float32 (see Notes). The rate tables are numbers, so changing `g_Orai`, `VSCC_alpha1` or the V_m trace in
CellBlender does not update them: rerun these tools.

The geometry now lives in the scenes. It was made by `build_geometry.py` from SpineApparatus's 1 µm
meshes (stretched to 4 µm, regions added); that tool and its inputs are in `archive/tools_20261217/`.

## Run N seeds

```bash
./run_seeds.sh -n 3 -t 35 -j 3                                            # soce_on, seeds 1-3, 35 ms each
./run_seeds.sh -m model/ideal_geom/tube_ER/soce_off.blend -n 3 -o soce_off # the control
```

| Handle | Meaning | Default |
|---|---|---|
| `-m SCENE` | scene `.blend` (or its `_files/mcell/output_data` folder) | `model/ideal_geom/tube_ER/soce_on.blend` |
| `-n N` | run seeds 1..N | 1 |
| `-s "1 5 9"` | run exactly these seeds (overrides `-n`) | – |
| `-t MS` | simulated time (ms) | 100 |
| `-j J` | seeds running at once (one CPU core each) | 1 |
| `-o NAME` | output directory `runs/NAME` | `<MS>ms_<N>seeds_<date-time>` |
| `-d DT` | MCell time step (s). Do not go coarser: IP3R binding already misses reactions at 1e-7 | 1e-7 |
| `-c MS` | stop a seed at MS ms if no RyR has opened by then (`soce.py`) | off |
| `-P` | skip plotting | plots |
| `MCELL_PROGRESS_MS` | progress line (t, open RyR, RyR openings, ER/cytosol Ca) in the log every MS | 10 |
| `MCELL_SNAP_MS` | save every free Ca2/Ca2_ER position every MS (`react_data/seed_N/snapshots/`, ~30 MB per seed for 2 s) for profiles along the dendrite: `python tools/plot_profile.py runs/NAME` | 5 |
| `PY`, `MCELL_PATH`, `CONDA_ENV` | MCell Python, MCell install, plotting env | CellBlender 4.4.3 paths, `erpm` |

`-t`/`-d` set the run length through `customization.py` (`MCELL_ITERATIONS`, `MCELL_TIME_STEP`), not by
editing the scene. Some molecules have a custom time step of 1e-7 s and counts are written every 100
steps, so with another `-d` check the scene. SOCE on/off, local/global sensing and the sensing window
are the scene (`-m`) and its parameters; the old `MCELL_SOCE*` variables are refused.

**Runtime.** About 7 min of wall time per simulated ms per seed at 1e-7 s: 35 ms is about 4 h, 100 ms about
12 h. Seeds run in parallel at the same speed, so use `-j` up to your core count. The script runs under
`caffeinate -i` on macOS, so the Mac stays awake with the lid open. With the lid closed it needs power and an external
display.

**Output** in `runs/NAME/` (outputs only; seeds run the scene's `output_data/` files in place, read at start-up,
so do not export that scene during a seed's first minute):
- `run_info.txt`: scene, seeds, length, SOCE parameters, git commit and wall time per seed;
- `model_dir.txt`: the scene's `output_data` folder (the plot tools read its geometry and rate tables);
- `logs/model.diff`: uncommitted changes to the scene at launch (rate tables and data model as a stat only), if any;
- `logs/seed_N.log`, with a progress line every 10 ms;
- `react_data/seed_0000N/`: MCell counts plus `soce_sensor.csv` and `soce_sites.json`;
- `results/`: the same panels as `runs/35ms_seed1/results`, averaged over every finished seed. The figures follow the ERPM
  plotting standard: `ca_cyto`, `ca_cyto_norm`, `ca_spine`, `ca_er`, `stimulus_voltage`,
  `flux_rates_{er,cyto}_<span>`, `budget.csv`, and clean panels in `results/fig/`.

Stop a seed early and keep its counts: `touch runs/NAME/STOP_<seed>` (`runs/NAME/STOP` for all); the seed
ends at its next 1 ms of simulated time. Killing the process can lose buffered counts.

To replot, or to plot only some seeds:
`python tools/plot_run.py runs/NAME --seeds 1 2 --smooth-ms 0.2` (erpm env). Runs made before the scenes
(no `model_dir.txt`) are plotted with the soce_on scene's geometry and tables, which are theirs.

**Stimulus.** At t = 0 the model releases 1000 glutamate (`n_glu`). V_m(t) is the SpineApparatus
trace (`tools/v_original.csv`: rest −65 mV, EPSP +25 mV at 2.9 ms, bAP peak +3.2 mV at 13.2 ms) for 0-50 ms, then
relaxes to −65 mV (τ 21.8 ms, fitted on its last 15 ms); tables run to 2 s. Maria's ODE reads the same trace and the
ERPM ODE uses a formula fitted to it. Rebuild: `python tools/make_voltage_tables.py --end 2.0`.

## Long runs on the lab server

Once per machine, put the MCell paths in `mcell_paths.env` (gitignored; read by both run scripts):
```bash
export PY=/path/to/Blender-4.4.3-CellBlender/4.4/python/bin/python3.11
export MCELL_PATH=/path/to/Blender-4.4.3-CellBlender/4.4/extensions/system/cellblender/extensions/mcell
```
Then `./run_server.sh 2s_test 4` runs 4 seeds of 2 s of soce_on in a tmux session (`tmux attach -t 2s_test`;
nohup if no tmux), each stopped at 50 ms when no RyR has opened; `./run_server.sh soce_off_2s 4 4
model/ideal_geom/tube_ER/soce_off.blend` for the control (see `run_server.sh` for watching and stopping).
The server needs the scene folders (Git) but not Blender's GUI or CellBlender.

## View the geometry in Blender

The `.blend` scenes show the meshes as CellBlender objects. For a coloured view of the regions, and of
the Orai channels and STIM points of a run:

```bash
B=/Applications/Blender-4.4.3-CellBlender/blender.app/Contents/MacOS/Blender
$B --python tools/blender_view.py                                   # dendrite PM + ER
$B --python tools/blender_view.py -- --run runs/NAME --seed 1        # + Orai (orange), STIM (cyan), sensing balls
$B --python tools/blender_view.py -- --all                          # + helper objects (hidden; Outliner eye icon)
```

The script builds the meshes from a scene's exported `geometry/*.py` (`--scene X.blend`; default soce_on,
or the scene of `--run`), so it needs no CellBlender. Units are µm.
- **PM colours:** PSD red, spine head dark green, neck light green, dendrite shaft grey (transparent).
- **ER (SA) colours:** head SA dark purple, neck SA mid purple, low neck light purple, dendritic ER default purple.
- **Region attributes:** every region (`PM_noPSD`, `spine_noPSD`, `cylinder_receptors`, ...) is also a boolean face attribute. To show one, select the mesh, press Tab for Edit Mode, then *Select > By Attribute*. To list them, open the Spreadsheet editor.
- **Viewport:** the script sets Solid shading with Material colour and X-ray on, so the ER is visible through the PM. Press Numpad `.` to frame the selection.
- **Saving:** add `--save view.blend` to keep a .blend. Add `-b` before `--python` to build it without opening a window.

Molecule positions over time (CellBlender viz) are off: the scenes export no visualization data, because
writing every step would be enormous. To use them, enable Visualization Output in the scene with a step of
about 10000 (1 ms) and export molecules there.

## Tools

`tools/` is not tracked by Git.

| Script | What it does |
|---|---|
| `tools/scenes.py` | export scenes, or make a scene from a data model, with Blender headless |
| `tools/build_ladder_er.py` | builds `ladder_ER/soce_on` from `tube_ER/soce_on` (ER rungs + contact pads) |
| `tools/ode_to_mcell.py` | updates the ODE-derived named parameters (and Orai channels) of the scenes from `../ERPM` |
| `tools/make_voltage_tables.py` | rewrites the 12 V_m-driven rate tables (+ Orai flux) of the scenes |
| `tools/scene_dm.py` | shared by the two above: edit a scene's data model, rebuild and export the `.blend` |
| `tools/plot_run.py` | plots a run directory (above) |
| `tools/plot_profile.py` | Ca profiles along the dendrite from a run's snapshots |
| `tools/blender_view.py` | Blender view (above) |
| `tools/runmodel.py`, `tools/mesh.py` | helpers: the scene a run used; reading `geometry/*.py` |

`tools/v_original.csv` and `tools/vscc_flux_vs_V.csv` are inputs to `make_voltage_tables.py`.

## Notes

- **Equivalence with the old files.** The scenes were built from the hand-edited root model (commit 02066ec plus
  its uncommitted edits) and checked against it: MCell's own export of both, at 0 iterations, has the same 307
  rules (rates evaluated), 44 release sites, 63 counts, 54 molecules, surface classes, regions and
  initialization; the 13 rate tables are identical to full precision; all 63 counts at t = 0 are equal.
  `archive/build_scenes_20261217/` has the build and check scripts.
- **Seeds do not reproduce runs made before the scenes** (December 2026) step for step: rule order and rule
  names changed in the export (unnamed rules now have generated names, some rules moved between
  `model.bngl` and `subsystem.py`), which changes the random-number stream, not the model.
- **Geometry precision.** Blender stores mesh vertices as float32, so the stretched meshes (dendrite, ER,
  cylinder sides) moved by at most 6e-8 µm when they entered the `.blend`; topology and regions are unchanged.
- **Molecule placement failures.** CellBlender's export does not carry MCell's
  `model.warnings.molecule_placement_failure`, so it has MCell's default: a release site that cannot place
  all its molecules stops the run instead of warning.
- **Rebuilt `.blend` files are new binaries.** `tools/scenes.py new` (and the two generator tools) write
  identical `output_data/` files for the same data model (Blender runs with a fixed Python hash seed; a data
  model imported from the GUI differs only in CellBlender's cached parameter order,
  `parameter_system._extras`), but the `.blend` itself always shows as changed.
- **N_Orai.** Changing `N_Orai` in CellBlender alone is not enough: each channel has its own state
  (`Orai(id~k)`), rule pair and release site. `tools/ode_to_mcell.py` sets all of them.
- **sim_engines.** If CellBlender has loaded its simulation-engine plug-ins in a session (e.g. after an
  import), the exported `Scene.data_model.json` can gain a `sim_engines` block with local paths; the model
  files are unaffected. Export from a freshly opened `.blend` to avoid it.
- The old root model files, the geometry builder, `runfiles.py` and one-off figure scripts are in `archive/`
  (local only, not in Git).
