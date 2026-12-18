# WARNING: This is an automatically generated file and will be overwritten
#          by CellBlender on the next model export.

import os
import shared
import mcell as m

from parameters import *

# ---- subsystem ----

MODEL_PATH = os.path.dirname(os.path.abspath(__file__))

# Reactive PSD surface
PSD = m.SurfaceClass(
    name = 'PSD',
    type = m.SurfacePropertyType.REACTIVE
)

Surface_base = m.SurfaceClass(
    name = 'Surface_base',
    type = m.SurfacePropertyType.TRANSPARENT,
    affected_complex_pattern = m.Complex('Ca2', orientation = m.Orientation.DOWN)
)

Surface_cube = m.SurfaceClass(
    name = 'Surface_cube',
    type = m.SurfacePropertyType.ABSORPTIVE,
    affected_complex_pattern = m.AllMolecules
)

Ions_mushroom = m.SurfaceClass(
    name = 'Ions_mushroom',
    type = m.SurfacePropertyType.TRANSPARENT,
    affected_complex_pattern = m.AllMolecules
)

Cylinder_reflective = m.SurfaceClass(
    name = 'Cylinder_reflective',
    type = m.SurfacePropertyType.REFLECTIVE,
    affected_complex_pattern = m.AllMolecules
)

Cylinder_side = m.SurfaceClass(
    name = 'Cylinder_side',
    type = m.SurfacePropertyType.TRANSPARENT,
    affected_complex_pattern = m.AllMolecules
)

SA_membrane = m.SurfaceClass(
    name = 'SA_membrane',
    type = m.SurfacePropertyType.REFLECTIVE,
    affected_complex_pattern = m.AllMolecules
)

rxn_VSCC = m.ReactionRule(
    name = 'rxn_VSCC',
    reactants = [ m.Complex('VSCC', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC', orientation = m.Orientation.UP), m.Complex('Ca2@IN', compartment_name = 'IN') ],
    variable_rate = var_rate_rxn_VSCC_0
)

rxn_Orai_flux = m.ReactionRule(
    name = 'rxn_Orai_flux',
    reactants = [ m.Complex('Orai(s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(s~O)', orientation = m.Orientation.UP), m.Complex('Ca2@IN', compartment_name = 'IN') ],
    variable_rate = var_rate_rxn_Orai_flux_1
)

unnamed_reaction_rule_8 = m.ReactionRule(
    name = 'unnamed_reaction_rule_8',
    reactants = [ m.Complex('VSCC_0', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC_1', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_8_2
)

unnamed_reaction_rule_9 = m.ReactionRule(
    name = 'unnamed_reaction_rule_9',
    reactants = [ m.Complex('VSCC_1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC_2', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_9_3
)

unnamed_reaction_rule_10 = m.ReactionRule(
    name = 'unnamed_reaction_rule_10',
    reactants = [ m.Complex('VSCC_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC_3', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_10_4
)

unnamed_reaction_rule_11 = m.ReactionRule(
    name = 'unnamed_reaction_rule_11',
    reactants = [ m.Complex('VSCC_3', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_11_5
)

unnamed_reaction_rule_20 = m.ReactionRule(
    name = 'unnamed_reaction_rule_20',
    reactants = [ m.Complex('NMDAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_B', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_20_6
)

rxn_NMDAR = m.ReactionRule(
    name = 'rxn_NMDAR',
    reactants = [ m.Complex('NMDAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR', orientation = m.Orientation.UP), m.Complex('Ca2@IN', compartment_name = 'IN') ],
    variable_rate = var_rate_rxn_NMDAR_7
)

unnamed_reaction_rule_29 = m.ReactionRule(
    name = 'unnamed_reaction_rule_29',
    reactants = [ m.Complex('VSCC_1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC_0', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_29_8
)

unnamed_reaction_rule_30 = m.ReactionRule(
    name = 'unnamed_reaction_rule_30',
    reactants = [ m.Complex('VSCC_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC_1', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_30_9
)

unnamed_reaction_rule_31 = m.ReactionRule(
    name = 'unnamed_reaction_rule_31',
    reactants = [ m.Complex('VSCC_3', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC_2', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_31_10
)

unnamed_reaction_rule_32 = m.ReactionRule(
    name = 'unnamed_reaction_rule_32',
    reactants = [ m.Complex('VSCC', orientation = m.Orientation.UP) ],
    products = [ m.Complex('VSCC_3', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_32_11
)

unnamed_reaction_rule_33 = m.ReactionRule(
    name = 'unnamed_reaction_rule_33',
    reactants = [ m.Complex('NMDAR_B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR', orientation = m.Orientation.UP) ],
    variable_rate = var_rate_unnamed_reaction_rule_33_12
)

rxn_PMCA = m.ReactionRule(
    name = 'rxn_PMCA',
    reactants = [ m.Complex('PMCA1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PMCA', orientation = m.Orientation.UP) ],
    fwd_rate = k_PMCA_3
)

rxn_NCX = m.ReactionRule(
    name = 'rxn_NCX',
    reactants = [ m.Complex('NCX1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NCX', orientation = m.Orientation.UP) ],
    fwd_rate = k_NCX_3
)

rxn_SERCA_x2y2f = m.ReactionRule(
    name = 'rxn_SERCA_x2y2f',
    reactants = [ m.Complex('SERCAx2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAy2', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_x2y2
)

rxn_SERCA_x2y2r = m.ReactionRule(
    name = 'rxn_SERCA_x2y2r',
    reactants = [ m.Complex('SERCAy2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAx2', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_y2x2
)

SERCAy_to_SERCAx = m.ReactionRule(
    name = 'SERCAy_to_SERCAx',
    reactants = [ m.Complex('SERCAy', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAx', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_y0x0
)

SERCAx_to_SERCAy = m.ReactionRule(
    name = 'SERCAx_to_SERCAy',
    reactants = [ m.Complex('SERCAx', orientation = m.Orientation.UP) ],
    products = [ m.Complex('SERCAy', orientation = m.Orientation.UP) ],
    fwd_rate = k_SERCA_x0y0
)

NMDAR_2_to_NMDAR = m.ReactionRule(
    name = 'NMDAR_2_to_NMDAR',
    reactants = [ m.Complex('NMDAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR', orientation = m.Orientation.UP) ],
    fwd_rate = k_C20
)

NMDAR_to_NMDAR_2 = m.ReactionRule(
    name = 'NMDAR_to_NMDAR_2',
    reactants = [ m.Complex('NMDAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_0C2
)

NMDAR_2_to_NMDAR_D = m.ReactionRule(
    name = 'NMDAR_2_to_NMDAR_D',
    reactants = [ m.Complex('NMDAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_D', orientation = m.Orientation.UP) ],
    fwd_rate = k_C2D
)

NMDAR_D_to_NMDAR_2 = m.ReactionRule(
    name = 'NMDAR_D_to_NMDAR_2',
    reactants = [ m.Complex('NMDAR_D', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_DC2
)

NMDAR_2B_to_NMDAR_B = m.ReactionRule(
    name = 'NMDAR_2B_to_NMDAR_B',
    reactants = [ m.Complex('NMDAR_2B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_B', orientation = m.Orientation.UP) ],
    fwd_rate = k_C20b
)

NMDAR_B_to_NMDAR_2B = m.ReactionRule(
    name = 'NMDAR_B_to_NMDAR_2B',
    reactants = [ m.Complex('NMDAR_B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_2B', orientation = m.Orientation.UP) ],
    fwd_rate = k_0C2b
)

NMDAR_2B_to_NMDAR_DB = m.ReactionRule(
    name = 'NMDAR_2B_to_NMDAR_DB',
    reactants = [ m.Complex('NMDAR_2B', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_DB', orientation = m.Orientation.UP) ],
    fwd_rate = k_C2D
)

NMDAR_DB_to_NMDAR_2B = m.ReactionRule(
    name = 'NMDAR_DB_to_NMDAR_2B',
    reactants = [ m.Complex('NMDAR_DB', orientation = m.Orientation.UP) ],
    products = [ m.Complex('NMDAR_2B', orientation = m.Orientation.UP) ],
    fwd_rate = k_DC2
)

AMPAR_2_to_AMPAR = m.ReactionRule(
    name = 'AMPAR_2_to_AMPAR',
    reactants = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C20
)

AMPAR_to_AMPAR_2 = m.ReactionRule(
    name = 'AMPAR_to_AMPAR_2',
    reactants = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_0C2
)

AMPAR_1_to_AMPAR_3 = m.ReactionRule(
    name = 'AMPAR_1_to_AMPAR_3',
    reactants = [ m.Complex('AMPAR_1', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_3', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C1C3
)

AMPAR_3_to_AMPAR_1 = m.ReactionRule(
    name = 'AMPAR_3_to_AMPAR_1',
    reactants = [ m.Complex('AMPAR_3', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_1', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C3C1
)

AMPAR_2_to_AMPAR_4 = m.ReactionRule(
    name = 'AMPAR_2_to_AMPAR_4',
    reactants = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C2C4
)

AMPAR_4_to_AMPAR_2 = m.ReactionRule(
    name = 'AMPAR_4_to_AMPAR_2',
    reactants = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_2', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C4C2
)

AMPAR_4_to_AMPAR_5 = m.ReactionRule(
    name = 'AMPAR_4_to_AMPAR_5',
    reactants = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C4C5
)

AMPAR_5_to_AMPAR_4 = m.ReactionRule(
    name = 'AMPAR_5_to_AMPAR_4',
    reactants = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_4', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C5C4
)

AMPAR_5_to_AMPAR = m.ReactionRule(
    name = 'AMPAR_5_to_AMPAR',
    reactants = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_C50
)

AMPAR_to_AMPAR_5 = m.ReactionRule(
    name = 'AMPAR_to_AMPAR_5',
    reactants = [ m.Complex('AMPAR', orientation = m.Orientation.UP) ],
    products = [ m.Complex('AMPAR_5', orientation = m.Orientation.UP) ],
    fwd_rate = k_AMPAR_0C5
)

RyR_O_a_0__to_RyR_C_a_0_ = m.ReactionRule(
    name = 'RyR_O_a_0__to_RyR_C_a_0_',
    reactants = [ m.Complex('RyR_O(a~0)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~0)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_O_a_1__to_RyR_C_a_1_ = m.ReactionRule(
    name = 'RyR_O_a_1__to_RyR_C_a_1_',
    reactants = [ m.Complex('RyR_O(a~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~1)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_O_a_2__to_RyR_C_a_2_ = m.ReactionRule(
    name = 'RyR_O_a_2__to_RyR_C_a_2_',
    reactants = [ m.Complex('RyR_O(a~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~2)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_O_a_3__to_RyR_C_a_3_ = m.ReactionRule(
    name = 'RyR_O_a_3__to_RyR_C_a_3_',
    reactants = [ m.Complex('RyR_O(a~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~3)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

rxn_RyR_open = m.ReactionRule(
    name = 'rxn_RyR_open',
    reactants = [ m.Complex('RyR_C(a~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(a~4)', orientation = m.Orientation.UP) ],
    fwd_rate = alpha
)

RyR_O_a_4__to_RyR_C_a_4_ = m.ReactionRule(
    name = 'RyR_O_a_4__to_RyR_C_a_4_',
    reactants = [ m.Complex('RyR_O(a~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(a~4)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

rxn_RyR_open_I = m.ReactionRule(
    name = 'rxn_RyR_open_I',
    reactants = [ m.Complex('RyR_CI(a~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(a~4)', orientation = m.Orientation.UP) ],
    fwd_rate = alpha
)

RyR_OI_a_4__to_RyR_CI_a_4_ = m.ReactionRule(
    name = 'RyR_OI_a_4__to_RyR_CI_a_4_',
    reactants = [ m.Complex('RyR_OI(a~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(a~4)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_OI_a_0__to_RyR_CI_a_0_ = m.ReactionRule(
    name = 'RyR_OI_a_0__to_RyR_CI_a_0_',
    reactants = [ m.Complex('RyR_OI(a~0)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(a~0)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_OI_a_1__to_RyR_CI_a_1_ = m.ReactionRule(
    name = 'RyR_OI_a_1__to_RyR_CI_a_1_',
    reactants = [ m.Complex('RyR_OI(a~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(a~1)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_OI_a_2__to_RyR_CI_a_2_ = m.ReactionRule(
    name = 'RyR_OI_a_2__to_RyR_CI_a_2_',
    reactants = [ m.Complex('RyR_OI(a~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(a~2)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_OI_a_3__to_RyR_CI_a_3_ = m.ReactionRule(
    name = 'RyR_OI_a_3__to_RyR_CI_a_3_',
    reactants = [ m.Complex('RyR_OI(a~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(a~3)', orientation = m.Orientation.UP) ],
    fwd_rate = beta
)

RyR_CI_i_0__to_RyR_C_i_0_ = m.ReactionRule(
    name = 'RyR_CI_i_0__to_RyR_C_i_0_',
    reactants = [ m.Complex('RyR_CI(i~0)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~0)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_C_i_1__to_RyR_CI_i_1_ = m.ReactionRule(
    name = 'RyR_C_i_1__to_RyR_CI_i_1_',
    reactants = [ m.Complex('RyR_C(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

RyR_CI_i_1__to_RyR_C_i_1_ = m.ReactionRule(
    name = 'RyR_CI_i_1__to_RyR_C_i_1_',
    reactants = [ m.Complex('RyR_CI(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_C_i_2__to_RyR_CI_i_2_ = m.ReactionRule(
    name = 'RyR_C_i_2__to_RyR_CI_i_2_',
    reactants = [ m.Complex('RyR_C(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

RyR_CI_i_2__to_RyR_C_i_2_ = m.ReactionRule(
    name = 'RyR_CI_i_2__to_RyR_C_i_2_',
    reactants = [ m.Complex('RyR_CI(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_C_i_3__to_RyR_CI_i_3_ = m.ReactionRule(
    name = 'RyR_C_i_3__to_RyR_CI_i_3_',
    reactants = [ m.Complex('RyR_C(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

RyR_CI_i_3__to_RyR_C_i_3_ = m.ReactionRule(
    name = 'RyR_CI_i_3__to_RyR_C_i_3_',
    reactants = [ m.Complex('RyR_CI(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_C_i_4__to_RyR_CI_i_4_ = m.ReactionRule(
    name = 'RyR_C_i_4__to_RyR_CI_i_4_',
    reactants = [ m.Complex('RyR_C(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_CI(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = delta1
)

RyR_CI_i_4__to_RyR_C_i_4_ = m.ReactionRule(
    name = 'RyR_CI_i_4__to_RyR_C_i_4_',
    reactants = [ m.Complex('RyR_CI(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_C(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_OI_i_0__to_RyR_O_i_0_ = m.ReactionRule(
    name = 'RyR_OI_i_0__to_RyR_O_i_0_',
    reactants = [ m.Complex('RyR_OI(i~0)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~0)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_O_i_1__to_RyR_OI_i_1_ = m.ReactionRule(
    name = 'RyR_O_i_1__to_RyR_OI_i_1_',
    reactants = [ m.Complex('RyR_O(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

RyR_OI_i_1__to_RyR_O_i_1_ = m.ReactionRule(
    name = 'RyR_OI_i_1__to_RyR_O_i_1_',
    reactants = [ m.Complex('RyR_OI(i~1)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~1)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_O_i_2__to_RyR_OI_i_2_ = m.ReactionRule(
    name = 'RyR_O_i_2__to_RyR_OI_i_2_',
    reactants = [ m.Complex('RyR_O(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

RyR_OI_i_2__to_RyR_O_i_2_ = m.ReactionRule(
    name = 'RyR_OI_i_2__to_RyR_O_i_2_',
    reactants = [ m.Complex('RyR_OI(i~2)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~2)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_O_i_3__to_RyR_OI_i_3_ = m.ReactionRule(
    name = 'RyR_O_i_3__to_RyR_OI_i_3_',
    reactants = [ m.Complex('RyR_O(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

RyR_OI_i_3__to_RyR_O_i_3_ = m.ReactionRule(
    name = 'RyR_OI_i_3__to_RyR_O_i_3_',
    reactants = [ m.Complex('RyR_OI(i~3)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~3)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

RyR_O_i_4__to_RyR_OI_i_4_ = m.ReactionRule(
    name = 'RyR_O_i_4__to_RyR_OI_i_4_',
    reactants = [ m.Complex('RyR_O(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_OI(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = delta
)

RyR_OI_i_4__to_RyR_O_i_4_ = m.ReactionRule(
    name = 'RyR_OI_i_4__to_RyR_O_i_4_',
    reactants = [ m.Complex('RyR_OI(i~4)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('RyR_O(i~4)', orientation = m.Orientation.UP) ],
    fwd_rate = gamma
)

rxn_Gq_act1 = m.ReactionRule(
    name = 'rxn_Gq_act1',
    reactants = [ m.Complex('mGluR_Glu', orientation = m.Orientation.UP) ],
    products = [ m.Complex('mGluR_Glu', orientation = m.Orientation.UP), m.Complex('Gq_GTP', orientation = m.Orientation.UP) ],
    fwd_rate = k_Gq_act1
)

rxn_Gq_act2 = m.ReactionRule(
    name = 'rxn_Gq_act2',
    reactants = [ m.Complex('mGluR_Glu2', orientation = m.Orientation.UP) ],
    products = [ m.Complex('mGluR_Glu2', orientation = m.Orientation.UP), m.Complex('Gq_GTP', orientation = m.Orientation.UP) ],
    fwd_rate = k_Gq_act2
)

rxn_R7 = m.ReactionRule(
    name = 'rxn_R7',
    reactants = [ m.Complex('Gq_GTP', orientation = m.Orientation.UP) ],
    products = [ ],
    fwd_rate = k_Gq_off
)

Gq_GTP_plus_PLC_to_PLC_GqGTP = m.ReactionRule(
    name = 'Gq_GTP_plus_PLC_to_PLC_GqGTP',
    reactants = [ m.Complex('Gq_GTP', orientation = m.Orientation.UP), m.Complex('PLC', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PLC_GqGTP', orientation = m.Orientation.UP) ],
    fwd_rate = kf8
)

PLC_GqGTP_to_Gq_GTP_plus_PLC = m.ReactionRule(
    name = 'PLC_GqGTP_to_Gq_GTP_plus_PLC',
    reactants = [ m.Complex('PLC_GqGTP', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Gq_GTP', orientation = m.Orientation.UP), m.Complex('PLC', orientation = m.Orientation.UP) ],
    fwd_rate = kr8
)

Gq_GTP_plus_PLC_Ca_to_PLC_Ca_GqGTP = m.ReactionRule(
    name = 'Gq_GTP_plus_PLC_Ca_to_PLC_Ca_GqGTP',
    reactants = [ m.Complex('Gq_GTP', orientation = m.Orientation.UP), m.Complex('PLC_Ca', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PLC_Ca_GqGTP', orientation = m.Orientation.UP) ],
    fwd_rate = kf10
)

PLC_Ca_GqGTP_to_Gq_GTP_plus_PLC_Ca = m.ReactionRule(
    name = 'PLC_Ca_GqGTP_to_Gq_GTP_plus_PLC_Ca',
    reactants = [ m.Complex('PLC_Ca_GqGTP', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Gq_GTP', orientation = m.Orientation.UP), m.Complex('PLC_Ca', orientation = m.Orientation.UP) ],
    fwd_rate = kr10
)

rxn_R12 = m.ReactionRule(
    name = 'rxn_R12',
    reactants = [ m.Complex('PLC_Ca_GqGTP', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PLC_Ca', orientation = m.Orientation.UP) ],
    fwd_rate = kf12
)

rxn_R13 = m.ReactionRule(
    name = 'rxn_R13',
    reactants = [ m.Complex('PLC_GqGTP', orientation = m.Orientation.UP) ],
    products = [ m.Complex('PLC', orientation = m.Orientation.UP) ],
    fwd_rate = kf13
)

rxn_Orai_open_0 = m.ReactionRule(
    name = 'rxn_Orai_open_0',
    reactants = [ m.Complex('Orai(id~0,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~0,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_0 = m.ReactionRule(
    name = 'rxn_Orai_close_0',
    reactants = [ m.Complex('Orai(id~0,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~0,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_1 = m.ReactionRule(
    name = 'rxn_Orai_open_1',
    reactants = [ m.Complex('Orai(id~1,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~1,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_1 = m.ReactionRule(
    name = 'rxn_Orai_close_1',
    reactants = [ m.Complex('Orai(id~1,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~1,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_2 = m.ReactionRule(
    name = 'rxn_Orai_open_2',
    reactants = [ m.Complex('Orai(id~2,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~2,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_2 = m.ReactionRule(
    name = 'rxn_Orai_close_2',
    reactants = [ m.Complex('Orai(id~2,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~2,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_3 = m.ReactionRule(
    name = 'rxn_Orai_open_3',
    reactants = [ m.Complex('Orai(id~3,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~3,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_3 = m.ReactionRule(
    name = 'rxn_Orai_close_3',
    reactants = [ m.Complex('Orai(id~3,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~3,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_4 = m.ReactionRule(
    name = 'rxn_Orai_open_4',
    reactants = [ m.Complex('Orai(id~4,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~4,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_4 = m.ReactionRule(
    name = 'rxn_Orai_close_4',
    reactants = [ m.Complex('Orai(id~4,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~4,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_5 = m.ReactionRule(
    name = 'rxn_Orai_open_5',
    reactants = [ m.Complex('Orai(id~5,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~5,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_5 = m.ReactionRule(
    name = 'rxn_Orai_close_5',
    reactants = [ m.Complex('Orai(id~5,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~5,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_6 = m.ReactionRule(
    name = 'rxn_Orai_open_6',
    reactants = [ m.Complex('Orai(id~6,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~6,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_6 = m.ReactionRule(
    name = 'rxn_Orai_close_6',
    reactants = [ m.Complex('Orai(id~6,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~6,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_7 = m.ReactionRule(
    name = 'rxn_Orai_open_7',
    reactants = [ m.Complex('Orai(id~7,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~7,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_7 = m.ReactionRule(
    name = 'rxn_Orai_close_7',
    reactants = [ m.Complex('Orai(id~7,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~7,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_8 = m.ReactionRule(
    name = 'rxn_Orai_open_8',
    reactants = [ m.Complex('Orai(id~8,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~8,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_8 = m.ReactionRule(
    name = 'rxn_Orai_close_8',
    reactants = [ m.Complex('Orai(id~8,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~8,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_9 = m.ReactionRule(
    name = 'rxn_Orai_open_9',
    reactants = [ m.Complex('Orai(id~9,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~9,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_9 = m.ReactionRule(
    name = 'rxn_Orai_close_9',
    reactants = [ m.Complex('Orai(id~9,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~9,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_10 = m.ReactionRule(
    name = 'rxn_Orai_open_10',
    reactants = [ m.Complex('Orai(id~10,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~10,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_10 = m.ReactionRule(
    name = 'rxn_Orai_close_10',
    reactants = [ m.Complex('Orai(id~10,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~10,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_11 = m.ReactionRule(
    name = 'rxn_Orai_open_11',
    reactants = [ m.Complex('Orai(id~11,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~11,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_11 = m.ReactionRule(
    name = 'rxn_Orai_close_11',
    reactants = [ m.Complex('Orai(id~11,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~11,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_12 = m.ReactionRule(
    name = 'rxn_Orai_open_12',
    reactants = [ m.Complex('Orai(id~12,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~12,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_12 = m.ReactionRule(
    name = 'rxn_Orai_close_12',
    reactants = [ m.Complex('Orai(id~12,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~12,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_13 = m.ReactionRule(
    name = 'rxn_Orai_open_13',
    reactants = [ m.Complex('Orai(id~13,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~13,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_13 = m.ReactionRule(
    name = 'rxn_Orai_close_13',
    reactants = [ m.Complex('Orai(id~13,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~13,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_14 = m.ReactionRule(
    name = 'rxn_Orai_open_14',
    reactants = [ m.Complex('Orai(id~14,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~14,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_14 = m.ReactionRule(
    name = 'rxn_Orai_close_14',
    reactants = [ m.Complex('Orai(id~14,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~14,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_15 = m.ReactionRule(
    name = 'rxn_Orai_open_15',
    reactants = [ m.Complex('Orai(id~15,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~15,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_15 = m.ReactionRule(
    name = 'rxn_Orai_close_15',
    reactants = [ m.Complex('Orai(id~15,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~15,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_16 = m.ReactionRule(
    name = 'rxn_Orai_open_16',
    reactants = [ m.Complex('Orai(id~16,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~16,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_16 = m.ReactionRule(
    name = 'rxn_Orai_close_16',
    reactants = [ m.Complex('Orai(id~16,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~16,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_17 = m.ReactionRule(
    name = 'rxn_Orai_open_17',
    reactants = [ m.Complex('Orai(id~17,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~17,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_17 = m.ReactionRule(
    name = 'rxn_Orai_close_17',
    reactants = [ m.Complex('Orai(id~17,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~17,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_18 = m.ReactionRule(
    name = 'rxn_Orai_open_18',
    reactants = [ m.Complex('Orai(id~18,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~18,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_18 = m.ReactionRule(
    name = 'rxn_Orai_close_18',
    reactants = [ m.Complex('Orai(id~18,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~18,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_19 = m.ReactionRule(
    name = 'rxn_Orai_open_19',
    reactants = [ m.Complex('Orai(id~19,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~19,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_19 = m.ReactionRule(
    name = 'rxn_Orai_close_19',
    reactants = [ m.Complex('Orai(id~19,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~19,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

rxn_Orai_open_20 = m.ReactionRule(
    name = 'rxn_Orai_open_20',
    reactants = [ m.Complex('Orai(id~20,s~C)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~20,s~O)', orientation = m.Orientation.UP) ],
    fwd_rate = SOCE_on * k_Orai_open0
)

rxn_Orai_close_20 = m.ReactionRule(
    name = 'rxn_Orai_close_20',
    reactants = [ m.Complex('Orai(id~20,s~O)', orientation = m.Orientation.UP) ],
    products = [ m.Complex('Orai(id~20,s~C)', orientation = m.Orientation.UP) ],
    fwd_rate = k_Orai_close0
)

# ---- create subsystem object and add components ----

subsystem = m.Subsystem()
subsystem.add_surface_class(PSD)
subsystem.add_surface_class(Surface_base)
subsystem.add_surface_class(Surface_cube)
subsystem.add_surface_class(Ions_mushroom)
subsystem.add_surface_class(Cylinder_reflective)
subsystem.add_surface_class(Cylinder_side)
subsystem.add_surface_class(SA_membrane)
subsystem.add_reaction_rule(rxn_VSCC)
subsystem.add_reaction_rule(rxn_Orai_flux)
subsystem.add_reaction_rule(unnamed_reaction_rule_8)
subsystem.add_reaction_rule(unnamed_reaction_rule_9)
subsystem.add_reaction_rule(unnamed_reaction_rule_10)
subsystem.add_reaction_rule(unnamed_reaction_rule_11)
subsystem.add_reaction_rule(unnamed_reaction_rule_20)
subsystem.add_reaction_rule(rxn_NMDAR)
subsystem.add_reaction_rule(unnamed_reaction_rule_29)
subsystem.add_reaction_rule(unnamed_reaction_rule_30)
subsystem.add_reaction_rule(unnamed_reaction_rule_31)
subsystem.add_reaction_rule(unnamed_reaction_rule_32)
subsystem.add_reaction_rule(unnamed_reaction_rule_33)
subsystem.add_reaction_rule(rxn_PMCA)
subsystem.add_reaction_rule(rxn_NCX)
subsystem.add_reaction_rule(rxn_SERCA_x2y2f)
subsystem.add_reaction_rule(rxn_SERCA_x2y2r)
subsystem.add_reaction_rule(SERCAy_to_SERCAx)
subsystem.add_reaction_rule(SERCAx_to_SERCAy)
subsystem.add_reaction_rule(NMDAR_2_to_NMDAR)
subsystem.add_reaction_rule(NMDAR_to_NMDAR_2)
subsystem.add_reaction_rule(NMDAR_2_to_NMDAR_D)
subsystem.add_reaction_rule(NMDAR_D_to_NMDAR_2)
subsystem.add_reaction_rule(NMDAR_2B_to_NMDAR_B)
subsystem.add_reaction_rule(NMDAR_B_to_NMDAR_2B)
subsystem.add_reaction_rule(NMDAR_2B_to_NMDAR_DB)
subsystem.add_reaction_rule(NMDAR_DB_to_NMDAR_2B)
subsystem.add_reaction_rule(AMPAR_2_to_AMPAR)
subsystem.add_reaction_rule(AMPAR_to_AMPAR_2)
subsystem.add_reaction_rule(AMPAR_1_to_AMPAR_3)
subsystem.add_reaction_rule(AMPAR_3_to_AMPAR_1)
subsystem.add_reaction_rule(AMPAR_2_to_AMPAR_4)
subsystem.add_reaction_rule(AMPAR_4_to_AMPAR_2)
subsystem.add_reaction_rule(AMPAR_4_to_AMPAR_5)
subsystem.add_reaction_rule(AMPAR_5_to_AMPAR_4)
subsystem.add_reaction_rule(AMPAR_5_to_AMPAR)
subsystem.add_reaction_rule(AMPAR_to_AMPAR_5)
subsystem.add_reaction_rule(RyR_O_a_0__to_RyR_C_a_0_)
subsystem.add_reaction_rule(RyR_O_a_1__to_RyR_C_a_1_)
subsystem.add_reaction_rule(RyR_O_a_2__to_RyR_C_a_2_)
subsystem.add_reaction_rule(RyR_O_a_3__to_RyR_C_a_3_)
subsystem.add_reaction_rule(rxn_RyR_open)
subsystem.add_reaction_rule(RyR_O_a_4__to_RyR_C_a_4_)
subsystem.add_reaction_rule(rxn_RyR_open_I)
subsystem.add_reaction_rule(RyR_OI_a_4__to_RyR_CI_a_4_)
subsystem.add_reaction_rule(RyR_OI_a_0__to_RyR_CI_a_0_)
subsystem.add_reaction_rule(RyR_OI_a_1__to_RyR_CI_a_1_)
subsystem.add_reaction_rule(RyR_OI_a_2__to_RyR_CI_a_2_)
subsystem.add_reaction_rule(RyR_OI_a_3__to_RyR_CI_a_3_)
subsystem.add_reaction_rule(RyR_CI_i_0__to_RyR_C_i_0_)
subsystem.add_reaction_rule(RyR_C_i_1__to_RyR_CI_i_1_)
subsystem.add_reaction_rule(RyR_CI_i_1__to_RyR_C_i_1_)
subsystem.add_reaction_rule(RyR_C_i_2__to_RyR_CI_i_2_)
subsystem.add_reaction_rule(RyR_CI_i_2__to_RyR_C_i_2_)
subsystem.add_reaction_rule(RyR_C_i_3__to_RyR_CI_i_3_)
subsystem.add_reaction_rule(RyR_CI_i_3__to_RyR_C_i_3_)
subsystem.add_reaction_rule(RyR_C_i_4__to_RyR_CI_i_4_)
subsystem.add_reaction_rule(RyR_CI_i_4__to_RyR_C_i_4_)
subsystem.add_reaction_rule(RyR_OI_i_0__to_RyR_O_i_0_)
subsystem.add_reaction_rule(RyR_O_i_1__to_RyR_OI_i_1_)
subsystem.add_reaction_rule(RyR_OI_i_1__to_RyR_O_i_1_)
subsystem.add_reaction_rule(RyR_O_i_2__to_RyR_OI_i_2_)
subsystem.add_reaction_rule(RyR_OI_i_2__to_RyR_O_i_2_)
subsystem.add_reaction_rule(RyR_O_i_3__to_RyR_OI_i_3_)
subsystem.add_reaction_rule(RyR_OI_i_3__to_RyR_O_i_3_)
subsystem.add_reaction_rule(RyR_O_i_4__to_RyR_OI_i_4_)
subsystem.add_reaction_rule(RyR_OI_i_4__to_RyR_O_i_4_)
subsystem.add_reaction_rule(rxn_Gq_act1)
subsystem.add_reaction_rule(rxn_Gq_act2)
subsystem.add_reaction_rule(rxn_R7)
subsystem.add_reaction_rule(Gq_GTP_plus_PLC_to_PLC_GqGTP)
subsystem.add_reaction_rule(PLC_GqGTP_to_Gq_GTP_plus_PLC)
subsystem.add_reaction_rule(Gq_GTP_plus_PLC_Ca_to_PLC_Ca_GqGTP)
subsystem.add_reaction_rule(PLC_Ca_GqGTP_to_Gq_GTP_plus_PLC_Ca)
subsystem.add_reaction_rule(rxn_R12)
subsystem.add_reaction_rule(rxn_R13)
subsystem.add_reaction_rule(rxn_Orai_open_0)
subsystem.add_reaction_rule(rxn_Orai_close_0)
subsystem.add_reaction_rule(rxn_Orai_open_1)
subsystem.add_reaction_rule(rxn_Orai_close_1)
subsystem.add_reaction_rule(rxn_Orai_open_2)
subsystem.add_reaction_rule(rxn_Orai_close_2)
subsystem.add_reaction_rule(rxn_Orai_open_3)
subsystem.add_reaction_rule(rxn_Orai_close_3)
subsystem.add_reaction_rule(rxn_Orai_open_4)
subsystem.add_reaction_rule(rxn_Orai_close_4)
subsystem.add_reaction_rule(rxn_Orai_open_5)
subsystem.add_reaction_rule(rxn_Orai_close_5)
subsystem.add_reaction_rule(rxn_Orai_open_6)
subsystem.add_reaction_rule(rxn_Orai_close_6)
subsystem.add_reaction_rule(rxn_Orai_open_7)
subsystem.add_reaction_rule(rxn_Orai_close_7)
subsystem.add_reaction_rule(rxn_Orai_open_8)
subsystem.add_reaction_rule(rxn_Orai_close_8)
subsystem.add_reaction_rule(rxn_Orai_open_9)
subsystem.add_reaction_rule(rxn_Orai_close_9)
subsystem.add_reaction_rule(rxn_Orai_open_10)
subsystem.add_reaction_rule(rxn_Orai_close_10)
subsystem.add_reaction_rule(rxn_Orai_open_11)
subsystem.add_reaction_rule(rxn_Orai_close_11)
subsystem.add_reaction_rule(rxn_Orai_open_12)
subsystem.add_reaction_rule(rxn_Orai_close_12)
subsystem.add_reaction_rule(rxn_Orai_open_13)
subsystem.add_reaction_rule(rxn_Orai_close_13)
subsystem.add_reaction_rule(rxn_Orai_open_14)
subsystem.add_reaction_rule(rxn_Orai_close_14)
subsystem.add_reaction_rule(rxn_Orai_open_15)
subsystem.add_reaction_rule(rxn_Orai_close_15)
subsystem.add_reaction_rule(rxn_Orai_open_16)
subsystem.add_reaction_rule(rxn_Orai_close_16)
subsystem.add_reaction_rule(rxn_Orai_open_17)
subsystem.add_reaction_rule(rxn_Orai_close_17)
subsystem.add_reaction_rule(rxn_Orai_open_18)
subsystem.add_reaction_rule(rxn_Orai_close_18)
subsystem.add_reaction_rule(rxn_Orai_open_19)
subsystem.add_reaction_rule(rxn_Orai_close_19)
subsystem.add_reaction_rule(rxn_Orai_open_20)
subsystem.add_reaction_rule(rxn_Orai_close_20)

# load subsystem information from bngl file
subsystem.load_bngl_molecule_types_and_reaction_rules(os.path.join(MODEL_PATH, 'model.bngl'), shared.parameter_overrides)

# set additional information about species and molecule types that cannot be stored in BNGL,
# elementary molecule types are already in the subsystem after they were loaded from BNGL
def set_bngl_molecule_types_info(subsystem):
    AMPAR = subsystem.find_elementary_molecule_type('AMPAR')
    assert AMPAR, "Elementary molecule type 'AMPAR' was not found"
    AMPAR.diffusion_constant_2d = 0

    AMPAR_0 = subsystem.find_elementary_molecule_type('AMPAR_0')
    assert AMPAR_0, "Elementary molecule type 'AMPAR_0' was not found"
    AMPAR_0.diffusion_constant_2d = 0
    AMPAR_0.custom_time_step = 1e-7

    AMPAR_1 = subsystem.find_elementary_molecule_type('AMPAR_1')
    assert AMPAR_1, "Elementary molecule type 'AMPAR_1' was not found"
    AMPAR_1.diffusion_constant_2d = 0

    AMPAR_2 = subsystem.find_elementary_molecule_type('AMPAR_2')
    assert AMPAR_2, "Elementary molecule type 'AMPAR_2' was not found"
    AMPAR_2.diffusion_constant_2d = 0

    AMPAR_3 = subsystem.find_elementary_molecule_type('AMPAR_3')
    assert AMPAR_3, "Elementary molecule type 'AMPAR_3' was not found"
    AMPAR_3.diffusion_constant_2d = 0

    AMPAR_4 = subsystem.find_elementary_molecule_type('AMPAR_4')
    assert AMPAR_4, "Elementary molecule type 'AMPAR_4' was not found"
    AMPAR_4.diffusion_constant_2d = 0

    AMPAR_5 = subsystem.find_elementary_molecule_type('AMPAR_5')
    assert AMPAR_5, "Elementary molecule type 'AMPAR_5' was not found"
    AMPAR_5.diffusion_constant_2d = 0

    Bf = subsystem.find_elementary_molecule_type('Bf')
    assert Bf, "Elementary molecule type 'Bf' was not found"
    Bf.diffusion_constant_2d = 0

    Bm = subsystem.find_elementary_molecule_type('Bm')
    assert Bm, "Elementary molecule type 'Bm' was not found"
    Bm.diffusion_constant_3d = D_Bm

    Ca2 = subsystem.find_elementary_molecule_type('Ca2')
    assert Ca2, "Elementary molecule type 'Ca2' was not found"
    Ca2.diffusion_constant_3d = D_Ca2

    Ca2_ER = subsystem.find_elementary_molecule_type('Ca2_ER')
    assert Ca2_ER, "Elementary molecule type 'Ca2_ER' was not found"
    Ca2_ER.diffusion_constant_3d = D_Ca2_ER

    CaBf = subsystem.find_elementary_molecule_type('CaBf')
    assert CaBf, "Elementary molecule type 'CaBf' was not found"
    CaBf.diffusion_constant_2d = 0

    CaBm = subsystem.find_elementary_molecule_type('CaBm')
    assert CaBm, "Elementary molecule type 'CaBm' was not found"
    CaBm.diffusion_constant_3d = D_CaBm

    Gq_GTP = subsystem.find_elementary_molecule_type('Gq_GTP')
    assert Gq_GTP, "Elementary molecule type 'Gq_GTP' was not found"
    Gq_GTP.diffusion_constant_2d = D_Gq

    IP3 = subsystem.find_elementary_molecule_type('IP3')
    assert IP3, "Elementary molecule type 'IP3' was not found"
    IP3.diffusion_constant_3d = D_IP3

    IP3R = subsystem.find_elementary_molecule_type('IP3R')
    assert IP3R, "Elementary molecule type 'IP3R' was not found"
    IP3R.diffusion_constant_2d = 0

    NCX = subsystem.find_elementary_molecule_type('NCX')
    assert NCX, "Elementary molecule type 'NCX' was not found"
    NCX.diffusion_constant_2d = 0

    NCX1 = subsystem.find_elementary_molecule_type('NCX1')
    assert NCX1, "Elementary molecule type 'NCX1' was not found"
    NCX1.diffusion_constant_2d = 0

    NMDAR = subsystem.find_elementary_molecule_type('NMDAR')
    assert NMDAR, "Elementary molecule type 'NMDAR' was not found"
    NMDAR.diffusion_constant_2d = 0

    NMDAR_0 = subsystem.find_elementary_molecule_type('NMDAR_0')
    assert NMDAR_0, "Elementary molecule type 'NMDAR_0' was not found"
    NMDAR_0.diffusion_constant_2d = 0
    NMDAR_0.custom_time_step = 1e-7

    NMDAR_0B = subsystem.find_elementary_molecule_type('NMDAR_0B')
    assert NMDAR_0B, "Elementary molecule type 'NMDAR_0B' was not found"
    NMDAR_0B.diffusion_constant_2d = 0

    NMDAR_1 = subsystem.find_elementary_molecule_type('NMDAR_1')
    assert NMDAR_1, "Elementary molecule type 'NMDAR_1' was not found"
    NMDAR_1.diffusion_constant_2d = 0

    NMDAR_1B = subsystem.find_elementary_molecule_type('NMDAR_1B')
    assert NMDAR_1B, "Elementary molecule type 'NMDAR_1B' was not found"
    NMDAR_1B.diffusion_constant_2d = 0

    NMDAR_2 = subsystem.find_elementary_molecule_type('NMDAR_2')
    assert NMDAR_2, "Elementary molecule type 'NMDAR_2' was not found"
    NMDAR_2.diffusion_constant_2d = 0

    NMDAR_2B = subsystem.find_elementary_molecule_type('NMDAR_2B')
    assert NMDAR_2B, "Elementary molecule type 'NMDAR_2B' was not found"
    NMDAR_2B.diffusion_constant_2d = 0

    NMDAR_B = subsystem.find_elementary_molecule_type('NMDAR_B')
    assert NMDAR_B, "Elementary molecule type 'NMDAR_B' was not found"
    NMDAR_B.diffusion_constant_2d = 0

    NMDAR_D = subsystem.find_elementary_molecule_type('NMDAR_D')
    assert NMDAR_D, "Elementary molecule type 'NMDAR_D' was not found"
    NMDAR_D.diffusion_constant_2d = 0

    NMDAR_DB = subsystem.find_elementary_molecule_type('NMDAR_DB')
    assert NMDAR_DB, "Elementary molecule type 'NMDAR_DB' was not found"
    NMDAR_DB.diffusion_constant_2d = 0

    Orai = subsystem.find_elementary_molecule_type('Orai')
    assert Orai, "Elementary molecule type 'Orai' was not found"
    Orai.diffusion_constant_2d = 0

    PLC = subsystem.find_elementary_molecule_type('PLC')
    assert PLC, "Elementary molecule type 'PLC' was not found"
    PLC.diffusion_constant_2d = D_PLC

    PLC_Ca = subsystem.find_elementary_molecule_type('PLC_Ca')
    assert PLC_Ca, "Elementary molecule type 'PLC_Ca' was not found"
    PLC_Ca.diffusion_constant_2d = D_PLC

    PLC_Ca_GqGTP = subsystem.find_elementary_molecule_type('PLC_Ca_GqGTP')
    assert PLC_Ca_GqGTP, "Elementary molecule type 'PLC_Ca_GqGTP' was not found"
    PLC_Ca_GqGTP.diffusion_constant_2d = D_PLC

    PLC_GqGTP = subsystem.find_elementary_molecule_type('PLC_GqGTP')
    assert PLC_GqGTP, "Elementary molecule type 'PLC_GqGTP' was not found"
    PLC_GqGTP.diffusion_constant_2d = D_PLC

    PMCA = subsystem.find_elementary_molecule_type('PMCA')
    assert PMCA, "Elementary molecule type 'PMCA' was not found"
    PMCA.diffusion_constant_2d = 0

    PMCA1 = subsystem.find_elementary_molecule_type('PMCA1')
    assert PMCA1, "Elementary molecule type 'PMCA1' was not found"
    PMCA1.diffusion_constant_2d = 0

    RyR_C = subsystem.find_elementary_molecule_type('RyR_C')
    assert RyR_C, "Elementary molecule type 'RyR_C' was not found"
    RyR_C.diffusion_constant_2d = 0

    RyR_CI = subsystem.find_elementary_molecule_type('RyR_CI')
    assert RyR_CI, "Elementary molecule type 'RyR_CI' was not found"
    RyR_CI.diffusion_constant_2d = 0

    RyR_O = subsystem.find_elementary_molecule_type('RyR_O')
    assert RyR_O, "Elementary molecule type 'RyR_O' was not found"
    RyR_O.diffusion_constant_2d = 0

    RyR_OI = subsystem.find_elementary_molecule_type('RyR_OI')
    assert RyR_OI, "Elementary molecule type 'RyR_OI' was not found"
    RyR_OI.diffusion_constant_2d = 0

    SERCAx = subsystem.find_elementary_molecule_type('SERCAx')
    assert SERCAx, "Elementary molecule type 'SERCAx' was not found"
    SERCAx.diffusion_constant_2d = 0

    SERCAx1 = subsystem.find_elementary_molecule_type('SERCAx1')
    assert SERCAx1, "Elementary molecule type 'SERCAx1' was not found"
    SERCAx1.diffusion_constant_2d = 0

    SERCAx2 = subsystem.find_elementary_molecule_type('SERCAx2')
    assert SERCAx2, "Elementary molecule type 'SERCAx2' was not found"
    SERCAx2.diffusion_constant_2d = 0

    SERCAy = subsystem.find_elementary_molecule_type('SERCAy')
    assert SERCAy, "Elementary molecule type 'SERCAy' was not found"
    SERCAy.diffusion_constant_2d = 0

    SERCAy1 = subsystem.find_elementary_molecule_type('SERCAy1')
    assert SERCAy1, "Elementary molecule type 'SERCAy1' was not found"
    SERCAy1.diffusion_constant_2d = 0

    SERCAy2 = subsystem.find_elementary_molecule_type('SERCAy2')
    assert SERCAy2, "Elementary molecule type 'SERCAy2' was not found"
    SERCAy2.diffusion_constant_2d = 0

    VSCC = subsystem.find_elementary_molecule_type('VSCC')
    assert VSCC, "Elementary molecule type 'VSCC' was not found"
    VSCC.diffusion_constant_2d = 0

    VSCC_0 = subsystem.find_elementary_molecule_type('VSCC_0')
    assert VSCC_0, "Elementary molecule type 'VSCC_0' was not found"
    VSCC_0.diffusion_constant_2d = 0

    VSCC_1 = subsystem.find_elementary_molecule_type('VSCC_1')
    assert VSCC_1, "Elementary molecule type 'VSCC_1' was not found"
    VSCC_1.diffusion_constant_2d = 0

    VSCC_2 = subsystem.find_elementary_molecule_type('VSCC_2')
    assert VSCC_2, "Elementary molecule type 'VSCC_2' was not found"
    VSCC_2.diffusion_constant_2d = 0

    VSCC_3 = subsystem.find_elementary_molecule_type('VSCC_3')
    assert VSCC_3, "Elementary molecule type 'VSCC_3' was not found"
    VSCC_3.diffusion_constant_2d = 0
    VSCC_3.custom_time_step = 1e-7

    glu = subsystem.find_elementary_molecule_type('glu')
    assert glu, "Elementary molecule type 'glu' was not found"
    glu.diffusion_constant_3d = D_glu
    glu.custom_time_step = 1e-7

    mGluR = subsystem.find_elementary_molecule_type('mGluR')
    assert mGluR, "Elementary molecule type 'mGluR' was not found"
    mGluR.diffusion_constant_2d = 0

    mGluR_Glu = subsystem.find_elementary_molecule_type('mGluR_Glu')
    assert mGluR_Glu, "Elementary molecule type 'mGluR_Glu' was not found"
    mGluR_Glu.diffusion_constant_2d = 0

    mGluR_Glu2 = subsystem.find_elementary_molecule_type('mGluR_Glu2')
    assert mGluR_Glu2, "Elementary molecule type 'mGluR_Glu2' was not found"
    mGluR_Glu2.diffusion_constant_2d = 0

set_bngl_molecule_types_info(subsystem)
