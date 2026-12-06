# WARNING: This is an automatically generated file and will be overwritten
#          by CellBlender on the next model export.

import os
import shared
import mcell as m

from parameters import *
from subsystem import *
from geometry import *
MODEL_PATH = os.path.dirname(os.path.abspath(__file__))


# ---- instantiation ----

# ---- release sites ----

# ---- surface classes assignment ----

Mushroom_dendrite_PSD.surface_class = PSD
# OuterCube
Cube.surface_class = Surface_cube
# Mushroom_dendrite
Spine_base.surface_class = Ions_mushroom
# Cylinder_side1_surface
cylinder_side1.surface_class = Cylinder_side
# Cylinder_side2_surface
cylinder_side2.surface_class = Cylinder_side
head_neck.surface_class = Ions_mushroom
# SA_reflective
SA.surface_class = SA_membrane
# Mushroom_transparent
Mushroom_transparent.surface_class = Ions_mushroom
# Cylinder_reflective
Mushroom_dendrite_cylinder_reflect.surface_class = Cylinder_reflective
# ---- compartments assignment ----

Release_Site_1 = m.ReleaseSite(
    name = 'Release_Site_1',
    complex = m.Complex('Ca2'),
    region = Mushroom_dendrite - SA,   # was Mushroom_transparent - SA (spine only; shaft started empty)
    concentration = Ca_cyto_IC
)

Release_Site_2 = m.ReleaseSite(
    name = 'Release_Site_2',
    complex = m.Complex('PMCA', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_head,
    density = PMCA_IC_HEAD
)

Release_Site_3 = m.ReleaseSite(
    name = 'Release_Site_3',
    complex = m.Complex('PMCA', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_neck,
    density = PMCA_IC_NECK
)

Release_Site_4 = m.ReleaseSite(
    name = 'Release_Site_4',
    complex = m.Complex('NCX', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_head,
    density = NCX_IC_HEAD
)

Release_Site_5 = m.ReleaseSite(
    name = 'Release_Site_5',
    complex = m.Complex('NCX', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_neck,
    density = NCX_IC_NECK
)

Release_Site_6 = m.ReleaseSite(
    name = 'Release_Site_6',
    complex = m.Complex('Bm'),
    region = Mushroom_dendrite - SA,   # was Mushroom_transparent - SA (spine only)
    concentration = Bm_IC
)

Release_Site_7 = m.ReleaseSite(
    name = 'Release_Site_7',
    complex = m.Complex('Bf', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_spine,
    density = Bf_IC
)

# 5 Dec 2026: fixed buffer also on the shaft PM (same 4791/um^2), so the whole PM carries Bf as in the ODE
# (Bf_total = 4791/um^2 x A_PM). SpineApparatus/Maria place it on the spine PM only.
Release_Site_7_shaft = m.ReleaseSite(
    name = 'Release_Site_7_shaft',
    complex = m.Complex('Bf', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_cylinder_receptors,
    density = Bf_IC
)

# VSCC: n_VSCC_spine by number on the spine (head + neck + PSD; SpineApparatus count), shaft by density
Release_Site_8 = m.ReleaseSite(
    name = 'Release_Site_8',
    complex = m.Complex('VSCC_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_spine,
    number_to_release = n_VSCC_spine
)

Release_Site_8_shaft = m.ReleaseSite(
    name = 'Release_Site_8_shaft',
    complex = m.Complex('VSCC_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_cylinder_receptors,
    density = VSCC_density_shaft
)

Release_Site_9 = m.ReleaseSite(
    name = 'Release_Site_9',
    complex = m.Complex('NMDAR_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PSD,
    number_to_release = n_NMDAR
)

Release_Site_10 = m.ReleaseSite(
    name = 'Release_Site_10',
    complex = m.Complex('AMPAR_0', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PSD,
    number_to_release = n_AMPAR
)

Release_Site_11 = m.ReleaseSite(
    name = 'Release_Site_11',
    complex = m.Complex('glu'),
    shape = m.Shape.SPHERICAL,
    location = (0, 0, 1.655),
    site_diameter = 0,
    number_to_release = n_glu
)

Release_Site_12 = m.ReleaseSite(
    name = 'Release_Site_12',
    complex = m.Complex('Ca2_ER'),
    region = SA,
    concentration = Ca_ER_IC
)

Release_Site_13 = m.ReleaseSite(
    name = 'Release_Site_13',
    complex = m.Complex('SERCAx', orientation = m.Orientation.UP),
    region = SA,
    density = SERCA_IC
)

Release_Site_14 = m.ReleaseSite(
    name = 'Release_Site_14',
    complex = m.Complex('RyR_C(a~0, i~0)', orientation = m.Orientation.UP),
    region = SA,
    density = RyR_density               # 60 / 1.284 um2 (ODE); was number_to_release = 60
)

Release_Site_17 = m.ReleaseSite(
    name = 'Release_Site_17',
    complex = m.Complex('PMCA', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_cylinder_receptors,
    density = PMCA_IC_HEAD
)

Release_Site_18 = m.ReleaseSite(
    name = 'Release_Site_18',
    complex = m.Complex('NCX', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_cylinder_receptors,
    density = NCX_IC_HEAD
)

Release_Site_19 = m.ReleaseSite(
    name = 'Release_Site_19',
    complex = m.Complex('IP3'),
    region = Mushroom_dendrite- SA,
    concentration = IP3_IC
)

Release_Site_20 = m.ReleaseSite(
    name = 'Release_Site_20',
    complex = m.Complex('mGluR', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,   # spine + shaft without the PSD, as SpineApparatus (Mushroom_dendrite - PSD)
    density = mGluR_density
)

Release_Site_21 = m.ReleaseSite(
    name = 'Release_Site_21',
    complex = m.Complex('PLC', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    density = PLC_density * (1 - PLC_Ca_fraction)
)

# resting Ca-bound PLC fraction from the ODE
Release_Site_23 = m.ReleaseSite(
    name = 'Release_Site_23',
    complex = m.Complex('PLC_Ca', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    density = PLC_density * PLC_Ca_fraction
)

# ORIGINAL 8-subunit IP3R (single subunit conducts) — replaced by 24-state channel model, see README
#Release_Site_22 = m.ReleaseSite(
#    name = 'Release_Site_22',
#    complex = m.Complex('IP3R_000', orientation = m.Orientation.UP),
#    region = SA,
#    density = 26.389
#)
# density = 26.389 now seeds CHANNELS, not subunits -> 3x the IP3 binding sites of
# the published model. This is deliberate; see README ("Channel density").
Release_Site_22 = m.ReleaseSite(
    name = 'Release_Site_22',
    complex = m.Complex('IP3R(s1~000,s2~000,s3~000)', orientation = m.Orientation.UP),
    region = SA - SA_Spine_SA,   # 5 Dec 2026: shaft ER only, as SpineApparatus IP3R_dendrite (its published Fig 6
                                 # variant) and Means 2006 / Sharp 1993; was SA (homogeneous, 67 channels; now ~48)
    density = IP3R_density
)

# Orai1: one release site per channel (Orai(id~k), gate closed at t = 0, as the ODE), each at a
# random non-PSD PM position. Each channel has its own gate rules (model.bngl, SOCE block) so
# soce.py can drive it from the ER Ca near its own STIM point.
Release_Sites_Orai = [
    m.ReleaseSite(
        name = 'Release_Site_Orai_%d' % k,
        complex = m.Complex('Orai(id~%d,s~C)' % k, orientation = m.Orientation.UP),
        region = Mushroom_dendrite_PM_noPSD,
        number_to_release = 1
    )
    for k in range(int(N_Orai))
]

# ---- create instantiation object and add components ----

instantiation = m.Instantiation()
instantiation.add_geometry_object(presynapse)
instantiation.add_geometry_object(Cube)
instantiation.add_geometry_object(cylinder_side1)
instantiation.add_geometry_object(cylinder_side2)
instantiation.add_geometry_object(head_neck)
instantiation.add_geometry_object(Spine_base)
instantiation.add_geometry_object(Mushroom_dendrite)
instantiation.add_geometry_object(Mushroom_transparent)
instantiation.add_geometry_object(SA)
instantiation.add_release_site(Release_Site_1)
instantiation.add_release_site(Release_Site_2)
instantiation.add_release_site(Release_Site_3)
instantiation.add_release_site(Release_Site_4)
instantiation.add_release_site(Release_Site_5)
instantiation.add_release_site(Release_Site_6)
instantiation.add_release_site(Release_Site_7)
instantiation.add_release_site(Release_Site_7_shaft)
instantiation.add_release_site(Release_Site_8)
instantiation.add_release_site(Release_Site_8_shaft)
instantiation.add_release_site(Release_Site_9)
instantiation.add_release_site(Release_Site_10)
instantiation.add_release_site(Release_Site_11)
instantiation.add_release_site(Release_Site_12)
instantiation.add_release_site(Release_Site_13)
instantiation.add_release_site(Release_Site_14)
instantiation.add_release_site(Release_Site_17)
instantiation.add_release_site(Release_Site_18)
instantiation.add_release_site(Release_Site_19)
instantiation.add_release_site(Release_Site_20)
instantiation.add_release_site(Release_Site_21)
instantiation.add_release_site(Release_Site_22)
instantiation.add_release_site(Release_Site_23)
for _site in Release_Sites_Orai:
    instantiation.add_release_site(_site)

# load seed species information from bngl file
instantiation.load_bngl_compartments_and_seed_species(os.path.join(MODEL_PATH, 'model.bngl'), None, shared.parameter_overrides)

