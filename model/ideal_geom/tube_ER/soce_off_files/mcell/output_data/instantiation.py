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

Cube.surface_class = Surface_cube
cylinder_side1.surface_class = Cylinder_side
cylinder_side2.surface_class = Cylinder_side
head_neck.surface_class = Ions_mushroom
Spine_base.surface_class = Ions_mushroom
Mushroom_dendrite_cylinder_reflect.surface_class = Cylinder_reflective
Mushroom_dendrite_PSD.surface_class = PSD
Mushroom_transparent.surface_class = Ions_mushroom
SA.surface_class = SA_membrane
# ---- compartments assignment ----

Release_Site_1 = m.ReleaseSite(
    name = 'Release_Site_1',
    complex = m.Complex('Ca2'),
    region = (Mushroom_dendrite - SA),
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
    region = (Mushroom_dendrite - SA),
    concentration = Bm_IC
)

Release_Site_7 = m.ReleaseSite(
    name = 'Release_Site_7',
    complex = m.Complex('Bf', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_spine,
    density = Bf_IC
)

Release_Site_7_shaft = m.ReleaseSite(
    name = 'Release_Site_7_shaft',
    complex = m.Complex('Bf', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_cylinder_receptors,
    density = Bf_IC
)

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
    complex = m.Complex('RyR_C(a~0,i~0)', orientation = m.Orientation.UP),
    region = SA,
    density = RyR_density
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
    region = (Mushroom_dendrite - SA),
    concentration = IP3_IC
)

Release_Site_20 = m.ReleaseSite(
    name = 'Release_Site_20',
    complex = m.Complex('mGluR', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    density = mGluR_density
)

Release_Site_21 = m.ReleaseSite(
    name = 'Release_Site_21',
    complex = m.Complex('PLC', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    density = PLC_density * (1 - PLC_Ca_fraction)
)

Release_Site_22 = m.ReleaseSite(
    name = 'Release_Site_22',
    complex = m.Complex('IP3R(s1~0,s2~0,s3~0)', orientation = m.Orientation.UP),
    region = (SA - SA_Spine_SA),
    density = IP3R_density
)

Release_Site_23 = m.ReleaseSite(
    name = 'Release_Site_23',
    complex = m.Complex('PLC_Ca', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    density = PLC_density * PLC_Ca_fraction
)

Release_Site_Orai_0 = m.ReleaseSite(
    name = 'Release_Site_Orai_0',
    complex = m.Complex('Orai(id~0,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_1 = m.ReleaseSite(
    name = 'Release_Site_Orai_1',
    complex = m.Complex('Orai(id~1,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_2 = m.ReleaseSite(
    name = 'Release_Site_Orai_2',
    complex = m.Complex('Orai(id~2,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_3 = m.ReleaseSite(
    name = 'Release_Site_Orai_3',
    complex = m.Complex('Orai(id~3,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_4 = m.ReleaseSite(
    name = 'Release_Site_Orai_4',
    complex = m.Complex('Orai(id~4,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_5 = m.ReleaseSite(
    name = 'Release_Site_Orai_5',
    complex = m.Complex('Orai(id~5,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_6 = m.ReleaseSite(
    name = 'Release_Site_Orai_6',
    complex = m.Complex('Orai(id~6,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_7 = m.ReleaseSite(
    name = 'Release_Site_Orai_7',
    complex = m.Complex('Orai(id~7,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_8 = m.ReleaseSite(
    name = 'Release_Site_Orai_8',
    complex = m.Complex('Orai(id~8,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_9 = m.ReleaseSite(
    name = 'Release_Site_Orai_9',
    complex = m.Complex('Orai(id~9,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_10 = m.ReleaseSite(
    name = 'Release_Site_Orai_10',
    complex = m.Complex('Orai(id~10,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_11 = m.ReleaseSite(
    name = 'Release_Site_Orai_11',
    complex = m.Complex('Orai(id~11,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_12 = m.ReleaseSite(
    name = 'Release_Site_Orai_12',
    complex = m.Complex('Orai(id~12,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_13 = m.ReleaseSite(
    name = 'Release_Site_Orai_13',
    complex = m.Complex('Orai(id~13,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_14 = m.ReleaseSite(
    name = 'Release_Site_Orai_14',
    complex = m.Complex('Orai(id~14,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_15 = m.ReleaseSite(
    name = 'Release_Site_Orai_15',
    complex = m.Complex('Orai(id~15,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_16 = m.ReleaseSite(
    name = 'Release_Site_Orai_16',
    complex = m.Complex('Orai(id~16,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_17 = m.ReleaseSite(
    name = 'Release_Site_Orai_17',
    complex = m.Complex('Orai(id~17,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_18 = m.ReleaseSite(
    name = 'Release_Site_Orai_18',
    complex = m.Complex('Orai(id~18,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_19 = m.ReleaseSite(
    name = 'Release_Site_Orai_19',
    complex = m.Complex('Orai(id~19,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

Release_Site_Orai_20 = m.ReleaseSite(
    name = 'Release_Site_Orai_20',
    complex = m.Complex('Orai(id~20,s~C)', orientation = m.Orientation.UP),
    region = Mushroom_dendrite_PM_noPSD,
    number_to_release = 1
)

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
instantiation.add_release_site(Release_Site_Orai_0)
instantiation.add_release_site(Release_Site_Orai_1)
instantiation.add_release_site(Release_Site_Orai_2)
instantiation.add_release_site(Release_Site_Orai_3)
instantiation.add_release_site(Release_Site_Orai_4)
instantiation.add_release_site(Release_Site_Orai_5)
instantiation.add_release_site(Release_Site_Orai_6)
instantiation.add_release_site(Release_Site_Orai_7)
instantiation.add_release_site(Release_Site_Orai_8)
instantiation.add_release_site(Release_Site_Orai_9)
instantiation.add_release_site(Release_Site_Orai_10)
instantiation.add_release_site(Release_Site_Orai_11)
instantiation.add_release_site(Release_Site_Orai_12)
instantiation.add_release_site(Release_Site_Orai_13)
instantiation.add_release_site(Release_Site_Orai_14)
instantiation.add_release_site(Release_Site_Orai_15)
instantiation.add_release_site(Release_Site_Orai_16)
instantiation.add_release_site(Release_Site_Orai_17)
instantiation.add_release_site(Release_Site_Orai_18)
instantiation.add_release_site(Release_Site_Orai_19)
instantiation.add_release_site(Release_Site_Orai_20)

# load seed species information from bngl file
instantiation.load_bngl_compartments_and_seed_species(os.path.join(MODEL_PATH, 'model.bngl'), None, shared.parameter_overrides)

