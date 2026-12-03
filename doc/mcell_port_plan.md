# ERPM ODE → MCell: status, decisions, open items

Updated 3 Dec 2026. MCell 4.1.0 (CellBlender, Blender 4.4.3 Python). One 35 ms seed was run on 2 Dec
(`runs/35ms_seed1`, before the 3 Dec fixes below); see "First 35 ms run".

## How to run

```bash
cd ERPM_MCell
export MCELL_PATH=/Applications/Blender-4.4.3-CellBlender/blender.app/Contents/Resources/4.4/extensions/system/cellblender/extensions/mcell
PY=/Applications/Blender-4.4.3-CellBlender/blender.app/Contents/Resources/4.4/python/bin/python3.11

python3 tools/build_geometry.py    # only after changing the geometry settings
python3 tools/ode_to_mcell.py      # after every ODE calibration change (reads ../ERPM)
python tools/make_voltage_tables.py   # (erpm env) VSCC/NMDAR rate tables; --stimulus original (default) | ode
$PY model.py -seed 1               # 100 ms (1e6 iterations at 1e-7 s); est. ~11-12 h per seed
python tools/plot_run.py runs/<dir>   # (erpm env) Ca and flux-decomposition plots into <dir>/results
```

Environment switches: `MCELL_ITERATIONS`, `MCELL_TIME_STEP`, `MCELL_SEED`; `MCELL_SOCE=0` (no Orai),
`MCELL_SOCE_SENSE=local|global`, `MCELL_SOCE_DT` (sensing window, default 1e-3 s),
`MCELL_SOCE_RADIUS` (override the sensing radius in µm).

Smoke test (≈20 s): `MCELL_ITERATIONS=31 MCELL_SOCE_DT=1e-6 MCELL_SOCE_RADIUS=0.663 $PY model.py`

The model is now pure Python. `model.py`/`subsystem.py`/`instantiation.py`/`observables.py` still carry
CellBlender's "auto-generated" header, but **do not re-export from CellBlender**: it would overwrite these
edits.

## Decisions (2 Dec 2026)

| Topic | Decision |
|---|---|
| Geometry | Same frame as before (dendrite axis = y). Shaft and ER tube extended from y = ±0.5 to **±2 µm**; spine, SA head/neck and PSD unchanged. No ER–PM contact sites yet. |
| RyR | Fixed the inherited typo `RyR_C(i~2) <-> RyR_CI(i~1)` → `CI(i~2)`. C↔CI is a conformational step, so occupancy is kept, as in the other three lines and the ODE. Also fixed CI→OI to open only at `a~4` (OI→CI at any `a`), as in the ODE. |
| Kept from MCell | Bf, PMCA/NCX and their leaks, SERCA and the SA leak, NMDAR/AMPAR/VSCC kinetics, glutamate, **IP3R density 26.389 /µm²** (the ODE's 15 channels is probably too low). |
| From the ODE | IP3R and RyR kinetics, mGluR binding, Gq/PLC (R7–R14), IP3 decay, SOCE. Includes the current `k_IP3R_flux = 6.24e8` and `k16 = 2.0`. |
| Counts | Every membrane protein: ODE N / ODE area → density → × new area. |
| Gq | Gq_GDP is an implicit pool (it falls ≤ 1.2% in the ODE). Gq_GTP diffuses at 0.5 µm²/s (assumed); MCell needs a mobile partner for R8/R10. |
| SOCE | Two-state Orai per channel; gate rates set every 1 ms from ER Ca near its STIM point (below). |
| Run | 100 ms. |
| Stimulus (3 Dec, revised) | **MCell's original EPSP + bAP** (bAP peak +3.2 mV at 13.2 ms), reproduced exactly from the published tables and extended past their 50 ms end by relaxation to rest (τ 21.8 ms) up to 300 ms, for longer runs. The ODE stimulus (bAP at 2 ms) stays available: `make_voltage_tables.py --stimulus ode`. |
| mGluR (3 Dec, revised) | Uniform on spine + shaft without the PSD (`PM_noPSD`, 8,664), as SpineApparatus (`Mushroom_dendrite − PSD`). |
| VSCC (3 Dec) | **14 on the spine** (fixed number, head + neck + PSD) and the same density, 5.57/µm², on the shaft (69). Replaces 0.975/µm² random on all PM, which left seed 1 with no spine VSCC. |
| NCX / PMCA | Uniform on all PM (head, neck, PSD, shaft), unchanged, by decision; the literature (Lőrincz 2007, Burette 2010) is in `placement_literature.md`. |
| RyR / IP3R | Uniform on all ER for now, by decision (CA1 vs Purkinje reversal confirmed; see `placement_literature.md`). |
| SOCE layout (3 Dec) | Orai species and per-channel gate rules are in `model.bngl` (generated SOCE blocks), the Ca entry rule `rxn_Orai_flux` in `subsystem.py` (its V-dependent table in `parameters.py`), one release site per channel in `instantiation.py`, counts in `observables.py`. `soce.py` only does the STIM sensing. All channels start closed, as in the ODE. |

## Built

- **`tools/build_geometry.py`**: reads the frozen original meshes in `tools/geometry_1um/` and moves
  shaft/ER-tube vertices beyond |y| = 0.36 out by ±1.5 µm, keeping each vertex's (x, z), so every vertex
  stays on the original cylinder and tube. It then splits edges longer than 0.1 µm (children stay in
  their parent's plane), checks the meshes are closed, and adds regions `PM` (spine + shaft, no caps) and
  `PM_noPSD`, `spine_noPSD`. Output goes to `geometry/` and `geometry/geometry_summary.json`.
  Result: PM 15.03 µm² (shaft 12.52, spine 2.51), cytosol 3.30 µm³, ER 0.0942 µm³ / 2.54 µm².
- **`tools/ode_to_mcell.py`**: rewrites the generated block of `model.bngl` from
  `../ERPM/model/parameters.py`. **Basal R15 is re-balanced** against k16·IP3_basal for this geometry
  (4.70 s⁻¹ vs 3.09 s⁻¹ in the ODE geometry), because the PM/cytosol ratio dropped from 6.84 to 4.49 µm⁻¹.
- **`model.bngl`**: RyR fixes. The old mGluR/PLC/PIP2 pathway is replaced by the Gq form (old rules kept
  as comments):

  ```
  mGluR + glu <-> mGluR_Glu <-> mGluR_Glu2          (k_mG_f/b, k_GG_f/b)
  mGluR_Glu(2) -> same + Gq_GTP                      66.6 /s = k_act*Gq_tot/rho_mGluR
  Gq_GTP -> 0 (R7);  Gq_GTP + PLC(_Ca) <-> PLC(_Ca)_GqGTP (R8, R10)
  Ca + PLC(_GqGTP) <-> PLC_Ca(_GqGTP) (R9, R11);  R12, R13 hydrolysis
  PLC_Ca_GqGTP -> + IP3  257.9 /s (R14);  PLC_Ca -> + IP3 (R15, basal);  IP3 -> 0 (R16)
  ```

  Glutamate now raises IP3 only through Gq → PLC_Ca_GqGTP (R14). In the old model mGluR made IP3
  directly, and PLC's IP3 output did not depend on glutamate.
- **`tools/make_voltage_tables.py`**: rewrites the 12 voltage-driven rate tables in `parameters.py`
  (VSCC gating ×8, NMDAR Mg block/unblock, NMDAR flux, VSCC flux) from the ODE's V(t), 0–200 ms
  (10 µs steps to 5 ms, 25 µs to 50 ms, 100 µs after). Gating, Mg-block and NMDAR-flux formulas are the
  ODE's; with the original V(t) they reproduce the original CellBlender tables exactly. The VSCC flux is
  looked up by V from `tools/vscc_flux_vs_V.csv` (taken from the original table).
- **`instantiation.py`**:
  - Cytosolic Ca and Bm are now released in the **whole cytosol**. The original released them only in
    the spine volume, so the shaft started with no Ca and no Bm.
  - mGluR on `spine_noPSD`; PLC on `PM_noPSD` (previously also on the cut end caps). PLC_Ca is seeded
    at the ODE resting fraction.
  - VSCC: 0.975/µm² on all PM.
  - RyR: 46.7/µm² on the ER.
- **`soce.py`** (called from `customization.custom_init_and_run`): the STIM sensor only. It locates
  each Orai's STIM point and sensing volume, and every 1 ms sets that channel's gate rates. Per seed
  it writes `soce_sites.json` (channel/STIM positions, sensing volumes) and `soce_sensor.csv` (sensed
  Ca_ER and f per channel every window). The SOCE species, rules, releases and counts live in the
  standard files (see "SOCE layout" above).
- **`observables.py`**: adds IP3, mGluR_Glu(2), Gq_GTP, PLC species, and R14/R15/R16/Gq-activation counts.

Counts on the new mesh (smoke test):

| Molecule | Count |
|---|---:|
| mGluR | 8,664 |
| PLC | 1,689 |
| PLC_Ca | 42 |
| VSCC | 14 spine + 69 shaft |
| Orai | 21 |
| RyR | 118 |
| IP3R | 67 |
| PMCA | 12,493 |
| NCX | 1,777 |
| SERCA | 2,539 |
| Bf | 12,038 |
| Bm | 39,991 |
| Ca | 203 |
| Ca2_ER | 8,510 |
| IP3 | 96 |

## Where everything is placed (seed 1, measured after release, 3 Dec)

Region areas: PSD 0.210 µm²; spine head without PSD 1.782; spine neck 0.520; dendrite shaft 12.518 (PM
total 15.031). ER (SA object): spine-head SA 0.206, upper-neck SA 0.206, lower-neck SA 0.205, spine SA
base 0.101, dendritic ER tube 1.821 (ER total 2.539). Surface molecules are counted by the region of
the wall they sit on; volume molecules are "spine" if above the spine base (z > 0.50 µm).

| Molecule | Region in `instantiation.py` | Rule | PSD | Head (no PSD) | Neck | Shaft |
|---|---|---|---:|---:|---:|---:|
| NMDAR | `PSD` | 35 total | 35 | – | – | – |
| AMPAR | `PSD` | 278 total | 278 | – | – | – |
| mGluR | `PM_noPSD` (was `spine_noPSD` in this count: 1,068 head, 277 neck) | 584.6/µm² | – | spine ≈ 1,345 | | ≈ 7,300 |
| PLC (+ PLC_Ca) | `PM_noPSD` | 116.9/µm² (2.44% Ca-bound) | – | 124 + 1 | 41 + 1 | 1,524 + 40 |
| VSCC | `spine` (14 by number) + `cylinder_receptors` (5.57/µm²); this count was the old 0.975/µm² on `PM` | | 0 | 0 | 0 | 14 (now 14 spine, 69 shaft) |
| Orai | `PM_noPSD`, soce.py (area-weighted random walls) | 1.393/µm² → 21 | – | 3 | 3 | 15 |
| PMCA | `head`, `neck`, `cylinder_receptors` | 998/µm² | 222 | 1,766 | 519 | 12,493 |
| NCX | same as PMCA | 142/µm² | 29 | 253 | 73 | 1,777 |
| Bf (fixed buffer) | `spine` | 4,791/µm² | 1,001 | 8,556 | 2,481 | 0 |

| Molecule (ER membrane) | Region | Rule | Head SA | Upper neck SA | Lower neck SA | Spine SA base | Dendritic ER |
|---|---|---|---:|---:|---:|---:|---:|
| RyR | `SA` (all ER) | 46.7/µm² | 8 | 10 | 3 | 11 | 86 |
| IP3R | `SA` (all ER) | 26.389/µm² | 6 | 7 | 2 | 3 | 49 |
| SERCA | `SA` (all ER) | 1,000/µm² | 202 | 214 | 118 | 300 | 1,705 |

Volume molecules, uniform concentration: Ca 100 nM, Bm 20 µM, IP3 50 nM in the whole cytosol
(`Mushroom_dendrite − SA`): spine/shaft = 14/189, 3,276/36,715, 6/90. ER Ca 150 µM in the whole ER
(spine part 3,246, shaft part 5,264). Glutamate: 500 molecules at one point in the cleft (0, 0, 1.655).

Density releases are random per seed, so small populations can miss the spine: with seed 1 **all 14
VSCC are on the shaft** (expected 2.3 on the spine; P(none) ≈ 8%).

## MCell bug: immobile surface reactants (found 3 Dec)

In MCell 4.1, a surface molecule with **D = 0** that is a reactant of **any surface–surface rule** fires
its unimolecular rules ~45–55× too fast, even if that rule's rate is 0 and no partner exists. Here
PLC_Ca (in `Gq_GTP + PLC_Ca`) made basal IP3 (R15) at ~200 s⁻¹ per molecule instead of 4.70: IP3 went
96 → 354 in the 35 ms run. Reproduced in a minimal box model (42 A, `A -> A + B`, 182 events vs 3.9
expected). Any D > 0 fixes it (1e-12 and 1e-10 cm²/s both give the correct rate), and binding rates
are unaffected (70 vs 63.7 expected at k = 0.042 µm²/N/s). Workaround: all PLC species get
`D_PLC = 1e-10` cm²/s (0.01 µm²/s, ~0.06 µm in 100 ms). Check any new immobile surface species that
joins a surface–surface rule.

## First 35 ms run (2 Dec, seed 1, before the 3 Dec fixes)

4 h 04 min wall time (~7 min per simulated ms). Spine Ca peak 1.46 µM at 5 ms (NMDAR), whole-cytosol peak
1.97 µM at ~15 ms (the old bAP). ER Ca flat at 150 µM: RyR, IP3R and Orai never opened, SERCA moved
2 ions into the ER. Flux budget closed to 0.10% of gross flux. IP3 was inflated by the bug above, and
R14 fired 0 times; the ODE also gives only ~3 R14 events in 35 ms (PLC_Ca_GqGTP 0.86 by 35 ms).

## SOCE: Orai numbers

| Quantity | Value | Source |
|---|---|---|
| Orai density | 10 / 7.179 µm² = 1.393 /µm² → 21 channels | ODE N_Orai1 / A_PM |
| Conductance density | 4.752×10⁻¹⁴ S/µm² (= 4.752×10⁻⁵ pA mV⁻¹ µm⁻²) | Francis 2026, as in the ODE |
| Per channel g | 4.752e-14 / 1.393 = **34.1 fS** | the two above |
| E_Ca | 132.3 mV (2 mM out, 100 nM in, 310 K) | ODE formula |
| Flux per open channel at −65 mV | 2.10×10⁴ ions/s | g(E_Ca − V)/2e |
| Gate | f = 1/(1+(Ca_ER/60 µM)⁴), τ = 10 ms; f(150 µM) = 0.025 | ODE |

The total SOCE conductance per membrane area is identical to the ODE, and splitting it into channels
does not change the mean. 34 fS is at or above most single-channel CRAC estimates (roughly 10–25 fS,
from noise analysis in high Ca). If you lower g per channel, raise the density to keep the conductance
density. V_m(t) is recovered from MCell's own VSCC table (V = 49.14·ln(rate/8080); −65.04 mV at rest).
The table ends at ~50 ms and holds its last value after that.

## How much ER does one STIM "see" (sensing volume)

STIM sits on the ER at the point nearest its Orai (mean distance 0.32 µm here). Within one sensing window
Δt, a luminal Ca ion can reach that STIM from about ℓ = √(2·D·Δt) away along the ER. Diffusion is 1D
along the tube, because a 70 nm tube mixes radially in r²/2D ≈ 10 µs. So the volume a STIM averages over
is the ER within ℓ of it, about 2ℓ of tube.

| Δt (window) | ℓ (D = 220 µm²/s) | ER volume sensed (tube) | Ca2_ER ions at 150 µM | counting noise |
|---|---:|---:|---:|---:|
| 0.1 ms | 0.21 µm | 0.006 µm³ | ~540 | 4% |
| **1 ms (default)** | **0.66 µm** | **0.018 µm³** | **~1,650** | **2.5%** |
| 10 ms (= τ_STIM) | 2.1 µm | whole 4 µm ER | ~8,500 | 1% |

Two consequences:
- **Local only differs from global on short windows.** The gate integrates over τ = 10 ms, and in 10 ms
  free luminal Ca (220 µm²/s) spreads ~2 µm. So on the gate's own timescale a STIM effectively sees most
  of this 4 µm ER. Local vs global sensing can only differ for fast, sharp depletion (e.g. near the spine
  in the first few ms), or if luminal D is lower (ER buffering would do that).
- **Hill-4 makes small biases large.** f changes ~4% per 1% change in Ca_ER near rest. The 2.5% counting
  noise is averaged by the τ = 10 ms gate, but per-window noise still enters f nonlinearly. In the smoke
  test the sensed values were 139–155 µM against the true 150 µM, giving f = 0.022–0.034 around 0.025.

Implementation: `soce.py` counts Ca2_ER ions within ℓ of each STIM point, from all ER ion positions,
every Δt. It divides by the ER volume inside that ball, computed once by Monte Carlo against the ER mesh:
0.018 µm³ on the shaft, 0.010 µm³ at the closed ER ends, ~0.034 µm³ in the spine (SA). `global` mode
uses the whole-ER concentration, the ODE-equivalent control.

## Bf: what MCell and the ODE actually contain

| | MCell (kept) | ODE |
|---|---|---|
| Form | immobile, **membrane-bound** on the spine head + neck (4791 /µm²) | volume species, uniform |
| Molecules | 12,038 (spine only) | 4,791 in 1.05 µm³ |
| As a concentration | 74 µM in the spine volume (0.27 µm³); 19 µM if spread over the old 1.05 µm³ | 7.6 µM |
| Buffer capacity κ ≈ B/K_d (K_d = 2 µM) | ~37 in the spine | ~3.8 |

Bm (20 µM, K_d 1 µM) adds κ ≈ 17 to both. Total in the spine: MCell ~54 vs ODE ~20, so the ODE is
under-buffered relative to MCell, as you suspected. The ODE reading "4791" as a molecule count looks like
a units slip: MCell's 4791 is a density per µm².

**Open for the new geometry:** the shaft has no Bf at all (κ ≈ 17 from Bm only), while the spine has ~54.
The original 1 µm shaft also had none, but its spine dominated. Options: keep spine-only (published
model), or put Bf on all PM at 4791/µm² (+60,000 molecules). That changes shaft buffering, run cost, and
what the ODE should match.

## Open items

1. Bf placement on the shaft (above).
2. **Rest is not re-calibrated for this geometry.** MCell keeps its own PM leaks and SERCA, which were
   balanced at 100 nM / 150 µM on the 1 µm mesh. Two things will push resting Ca_c up:
   - SOCE adds ~0.5 open channels × 2.1×10⁴ ions/s ≈ 1.1×10⁴ ions/s at rest, roughly 10% of PM pump
     turnover.
   - The shaft has no Bf.

   ODE rest with SOCE is Ca_c 113.6 nM, ER 138.3 µM (`--eqm` now converges). Check the first ms of a run;
   if Ca_c drifts, recalibrate the PM leak with SOCE on.
3. Gq_GTP D = 0.5 µm²/s is an assumption; the well-mixed ODE is the infinite-D limit.
4. mGluR is back on spine + shaft (SpineApparatus layout). Spine-only placement gave a 3.0–3.6% bound
   fraction (ODE 2.7%); with shaft receptors the whole-cell fraction is ~6× lower, because the shaft
   receptors see little glutamate.
5. VSCC: 14 on the spine, 69 on the shaft (same density, 5.57/µm²). The literature gives 1–20 per CA1
   spine (Sabatini & Svoboda 2000), so 14 is at the high end; shaft enrichment at contact sites is
   for the contact-site design.
10. Orai density: still the ODE's 10 channels / 7.18 µm² = 1.39/µm² (21 here), randomly placed; no
   neuronal Orai density or clustering data found (puncta in 40–63% of cultured spines only).
6. Run cost: 35 ms took 4 h 04 min → ~11–12 h for 100 ms. The SOCE update reads ~8,500 ER ion positions
   once per ms (negligible).
7. ER–PM contact sites: postponed. The geometry tool and the per-channel STIM sensing are set up so
   contact patches can be added as PM/ER regions later.
8. **NMDAR binds far less glutamate than in the ODE.** In MCell only 1–3 of 35 NMDARs are doubly bound
   in the first ms (ODE: ~25, well-mixed cleft), so ODE-level NMDAR current (~2.4 open after the bAP)
   is not reached. Pre-existing (old run: 0–2 open). Options: more glutamate, a smaller cleft, or
   accept it as the spatial result.
9. **VSCC single-channel flux differs.** MCell's table gives 2.5×10⁶ ions/s at −65 mV; the ODE formula
   (γ_VSCC·N_A/2F·GHK) gives 1.7×10⁷ at rest and is 7–60× larger over the bAP range. Kept MCell's.
