# ERPM_MCell

MCell 4.1 model of a mushroom spine on a 4 µm dendrite (y = −2…2 µm) with ER/spine apparatus, matched to
the ERPM ODE model (`../ERPM`): RyR, IP3R, mGluR–Gq–PLC–IP3, and SOCE (STIM sensing as a local ER-Ca
boundary condition on Orai).

See [doc/mcell_port_plan.md](doc/mcell_port_plan.md) for decisions, parameters and open items.

```bash
export MCELL_PATH=/Applications/Blender-4.4.3-CellBlender/blender.app/Contents/Resources/4.4/extensions/system/cellblender/extensions/mcell
PY=/Applications/Blender-4.4.3-CellBlender/blender.app/Contents/Resources/4.4/python/bin/python3.11

python3 tools/build_geometry.py   # geometry/ from tools/geometry_1um/
python3 tools/ode_to_mcell.py     # generated parameter block in model.bngl, from ../ERPM
python tools/make_voltage_tables.py  # (erpm env) VSCC/NMDAR rate tables; --stimulus original (default) | ode
$PY model.py -seed 1              # 100 ms; MCELL_SOCE=0 | MCELL_SOCE_SENSE=global for controls
```
