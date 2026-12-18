# WARNING: This is an automatically generated file and will be overwritten
#          by CellBlender on the next model export.

import os
import shared
import mcell as m

from parameters import *
from subsystem import *
from geometry import *
MODEL_PATH = os.path.dirname(os.path.abspath(__file__))


# ---- observables ----

# ---- declaration of rxn rules defined in BNGL and used in counts ----
Ca2Null = subsystem.find_reaction_rule('Ca2Null')
assert Ca2Null, "Reaction rule 'Ca2Null' was not found"

rxn_PMCA_leak = subsystem.find_reaction_rule('rxn_PMCA_leak')
assert rxn_PMCA_leak, "Reaction rule 'rxn_PMCA_leak' was not found"

rxn_NCX_leak = subsystem.find_reaction_rule('rxn_NCX_leak')
assert rxn_NCX_leak, "Reaction rule 'rxn_NCX_leak' was not found"

rxn_SERCA1f = subsystem.find_reaction_rule('rxn_SERCA1f')
assert rxn_SERCA1f, "Reaction rule 'rxn_SERCA1f' was not found"

rxn_SERCA1r = subsystem.find_reaction_rule('rxn_SERCA1r')
assert rxn_SERCA1r, "Reaction rule 'rxn_SERCA1r' was not found"

rxn_SERCA2f = subsystem.find_reaction_rule('rxn_SERCA2f')
assert rxn_SERCA2f, "Reaction rule 'rxn_SERCA2f' was not found"

rxn_SERCA2r = subsystem.find_reaction_rule('rxn_SERCA2r')
assert rxn_SERCA2r, "Reaction rule 'rxn_SERCA2r' was not found"

rxn_SERCA_y2y1f = subsystem.find_reaction_rule('rxn_SERCA_y2y1f')
assert rxn_SERCA_y2y1f, "Reaction rule 'rxn_SERCA_y2y1f' was not found"

rxn_SERCA_y2y1r = subsystem.find_reaction_rule('rxn_SERCA_y2y1r')
assert rxn_SERCA_y2y1r, "Reaction rule 'rxn_SERCA_y2y1r' was not found"

rxn_SERCA_y1y0f = subsystem.find_reaction_rule('rxn_SERCA_y1y0f')
assert rxn_SERCA_y1y0f, "Reaction rule 'rxn_SERCA_y1y0f' was not found"

rxn_SERCA_y1y0r = subsystem.find_reaction_rule('rxn_SERCA_y1y0r')
assert rxn_SERCA_y1y0r, "Reaction rule 'rxn_SERCA_y1y0r' was not found"

rxn_SERCA_leak_x = subsystem.find_reaction_rule('rxn_SERCA_leak_x')
assert rxn_SERCA_leak_x, "Reaction rule 'rxn_SERCA_leak_x' was not found"

rxn_SERCA_leak_x1 = subsystem.find_reaction_rule('rxn_SERCA_leak_x1')
assert rxn_SERCA_leak_x1, "Reaction rule 'rxn_SERCA_leak_x1' was not found"

rxn_SERCA_leak_x2 = subsystem.find_reaction_rule('rxn_SERCA_leak_x2')
assert rxn_SERCA_leak_x2, "Reaction rule 'rxn_SERCA_leak_x2' was not found"

rxn_SERCA_leak_y = subsystem.find_reaction_rule('rxn_SERCA_leak_y')
assert rxn_SERCA_leak_y, "Reaction rule 'rxn_SERCA_leak_y' was not found"

rxn_SERCA_leak_y1 = subsystem.find_reaction_rule('rxn_SERCA_leak_y1')
assert rxn_SERCA_leak_y1, "Reaction rule 'rxn_SERCA_leak_y1' was not found"

rxn_SERCA_leak_y2 = subsystem.find_reaction_rule('rxn_SERCA_leak_y2')
assert rxn_SERCA_leak_y2, "Reaction rule 'rxn_SERCA_leak_y2' was not found"

rxn_RyR_flux_f = subsystem.find_reaction_rule('rxn_RyR_flux_f')
assert rxn_RyR_flux_f, "Reaction rule 'rxn_RyR_flux_f' was not found"

rxn_RyR_flux_r = subsystem.find_reaction_rule('rxn_RyR_flux_r')
assert rxn_RyR_flux_r, "Reaction rule 'rxn_RyR_flux_r' was not found"

rxn_R14 = subsystem.find_reaction_rule('rxn_R14')
assert rxn_R14, "Reaction rule 'rxn_R14' was not found"

rxn_R15 = subsystem.find_reaction_rule('rxn_R15')
assert rxn_R15, "Reaction rule 'rxn_R15' was not found"

rxn_IP3R_flux = subsystem.find_reaction_rule('rxn_IP3R_flux')
assert rxn_IP3R_flux, "Reaction rule 'rxn_IP3R_flux' was not found"

rxn_R16 = subsystem.find_reaction_rule('rxn_R16')
assert rxn_R16, "Reaction rule 'rxn_R16' was not found"


cterm_count_Ca2_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = Mushroom_transparent
)

count_Ca2_Mushroom_transparent = m.Count(
    name = 'Ca2_Mushroom_transparent',
    expression = cterm_count_Ca2_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_Mushroom_transparent.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_species = m.CountTerm(
    species_pattern = m.Complex('Ca2')
)

count_Ca2_World = m.Count(
    name = 'Ca2_World',
    expression = cterm_count_Ca2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_CaBm_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('CaBm'),
    region = Mushroom_transparent
)

count_CaBm_Mushroom_transparent = m.Count(
    name = 'CaBm_Mushroom_transparent',
    expression = cterm_count_CaBm_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBm_Mushroom_transparent.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_CaBf_species = m.CountTerm(
    species_pattern = m.Complex('CaBf', orientation = m.Orientation.UP)
)

count_CaBf_World = m.Count(
    name = 'CaBf_World',
    expression = cterm_count_CaBf_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBf_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Bf_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Bf', orientation = m.Orientation.UP),
    region = Mushroom_transparent
)

count_Bf_Mushroom_transparent = m.Count(
    name = 'Bf_Mushroom_transparent',
    expression = cterm_count_Bf_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bf_Mushroom_transparent.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Bm_species_Mushroom_transparent = m.CountTerm(
    species_pattern = m.Complex('Bm'),
    region = Mushroom_transparent
)

count_Bm_Mushroom_transparent = m.Count(
    name = 'Bm_Mushroom_transparent',
    expression = cterm_count_Bm_species_Mushroom_transparent,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Bm_Mushroom_transparent.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_VSCC_species = m.CountTerm(
    species_pattern = m.Complex('VSCC', orientation = m.Orientation.UP)
)

count_VSCC_World = m.Count(
    name = 'VSCC_World',
    expression = cterm_count_VSCC_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/VSCC_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_NMDAR_species = m.CountTerm(
    species_pattern = m.Complex('NMDAR', orientation = m.Orientation.UP)
)

count_NMDAR_World = m.Count(
    name = 'NMDAR_World',
    expression = cterm_count_NMDAR_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NMDAR_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_PMCA1_species = m.CountTerm(
    species_pattern = m.Complex('PMCA1', orientation = m.Orientation.UP)
)

count_PMCA1_World = m.Count(
    name = 'PMCA1_World',
    expression = cterm_count_PMCA1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PMCA1_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_NCX1_species = m.CountTerm(
    species_pattern = m.Complex('NCX1', orientation = m.Orientation.UP)
)

count_NCX1_World = m.Count(
    name = 'NCX1_World',
    expression = cterm_count_NCX1_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/NCX1_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_species_Spine_base = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = Spine_base
)

count_Ca2_Spine_base = m.Count(
    name = 'Ca2_Spine_base',
    expression = cterm_count_Ca2_species_Spine_base,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_Spine_base.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_species_cylinder_side1 = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = cylinder_side1
)

count_Ca2_cylinder_side1 = m.Count(
    name = 'Ca2_cylinder_side1',
    expression = cterm_count_Ca2_species_cylinder_side1,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_cylinder_side1.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_species_cylinder_side2 = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = cylinder_side2
)

count_Ca2_cylinder_side2 = m.Count(
    name = 'Ca2_cylinder_side2',
    expression = cterm_count_Ca2_species_cylinder_side2,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_cylinder_side2.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_species_head_neck = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = head_neck
)

count_Ca2_head_neck = m.Count(
    name = 'Ca2_head_neck',
    expression = cterm_count_Ca2_species_head_neck,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_head_neck.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_species_SA = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = SA
)

count_Ca2_SA = m.Count(
    name = 'Ca2_SA',
    expression = cterm_count_Ca2_species_SA,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_SA.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_ER_species_SA = m.CountTerm(
    species_pattern = m.Complex('Ca2_ER'),
    region = SA
)

count_Ca2_ER_SA = m.Count(
    name = 'Ca2_ER_SA',
    expression = cterm_count_Ca2_ER_species_SA,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_ER_SA.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_RyR_O_species = m.CountTerm(
    species_pattern = m.Complex('RyR_O', orientation = m.Orientation.UP)
)

count_RyR_O_World = m.Count(
    name = 'RyR_O_World',
    expression = cterm_count_RyR_O_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_O_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_species_Mushroom_dendrite = m.CountTerm(
    species_pattern = m.Complex('Ca2'),
    region = Mushroom_dendrite
)

count_Ca2_Mushroom_dendrite = m.Count(
    name = 'Ca2_Mushroom_dendrite',
    expression = cterm_count_Ca2_species_Mushroom_dendrite,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_Mushroom_dendrite.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_IP3R_ps_s1_110_s2_110_s3_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s1~110,s2~110,s3~110)', orientation = m.Orientation.UP)
)

count_IP3R_open_World = m.Count(
    name = 'IP3R_open_World',
    expression = cterm_count_IP3R_ps_s1_110_s2_110_s3_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_open_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_IP3R_species = m.CountTerm(
    species_pattern = m.Complex('IP3R', orientation = m.Orientation.UP)
)

count_IP3R_total_World = m.Count(
    name = 'IP3R_total_World',
    expression = cterm_count_IP3R_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_total_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_IP3R_ps_s1_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s1~110)', orientation = m.Orientation.UP)
)

count_IP3R_s1_110_World = m.Count(
    name = 'IP3R_s1_110_World',
    expression = cterm_count_IP3R_ps_s1_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_s1_110_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_IP3R_ps_s2_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s2~110)', orientation = m.Orientation.UP)
)

count_IP3R_s2_110_World = m.Count(
    name = 'IP3R_s2_110_World',
    expression = cterm_count_IP3R_ps_s2_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_s2_110_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_IP3R_ps_s3_110_pe__species = m.CountTerm(
    species_pattern = m.Complex('IP3R(s3~110)', orientation = m.Orientation.UP)
)

count_IP3R_s3_110_World = m.Count(
    name = 'IP3R_s3_110_World',
    expression = cterm_count_IP3R_ps_s3_110_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_s3_110_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_IP3R_flux = m.CountTerm(
    reaction_rule = rxn_IP3R_flux
)

count_IP3R_flux_World = m.Count(
    name = 'IP3R_flux_World',
    expression = cterm_count_rxn_IP3R_flux,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3R_flux_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_RyR_flux_f = m.CountTerm(
    reaction_rule = rxn_RyR_flux_f
)

count_RyR_flux_f_World = m.Count(
    name = 'RyR_flux_f_World',
    expression = cterm_count_rxn_RyR_flux_f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_flux_f_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_RyR_flux_r = m.CountTerm(
    reaction_rule = rxn_RyR_flux_r
)

count_RyR_flux_r_World = m.Count(
    name = 'RyR_flux_r_World',
    expression = cterm_count_rxn_RyR_flux_r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_flux_r_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

count_RyR_flux_net_World = m.Count(
    name = 'RyR_flux_net_World',
    expression = cterm_count_rxn_RyR_flux_f - cterm_count_rxn_RyR_flux_r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_flux_net_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA_leak_x = m.CountTerm(
    reaction_rule = rxn_SERCA_leak_x
)

cterm_count_rxn_SERCA_leak_x1 = m.CountTerm(
    reaction_rule = rxn_SERCA_leak_x1
)

cterm_count_rxn_SERCA_leak_x2 = m.CountTerm(
    reaction_rule = rxn_SERCA_leak_x2
)

cterm_count_rxn_SERCA_leak_y = m.CountTerm(
    reaction_rule = rxn_SERCA_leak_y
)

cterm_count_rxn_SERCA_leak_y1 = m.CountTerm(
    reaction_rule = rxn_SERCA_leak_y1
)

cterm_count_rxn_SERCA_leak_y2 = m.CountTerm(
    reaction_rule = rxn_SERCA_leak_y2
)

count_SERCA_leak_World = m.Count(
    name = 'SERCA_leak_World',
    expression = cterm_count_rxn_SERCA_leak_x + cterm_count_rxn_SERCA_leak_x1 + cterm_count_rxn_SERCA_leak_x2 + cterm_count_rxn_SERCA_leak_y + cterm_count_rxn_SERCA_leak_y1 + cterm_count_rxn_SERCA_leak_y2,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/SERCA_leak_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_RyR_open = m.CountTerm(
    reaction_rule = rxn_RyR_open
)

cterm_count_rxn_RyR_open_I = m.CountTerm(
    reaction_rule = rxn_RyR_open_I
)

count_RyR_opening_World = m.Count(
    name = 'RyR_opening_World',
    expression = cterm_count_rxn_RyR_open + cterm_count_rxn_RyR_open_I,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/RyR_opening_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA_y2y1f = m.CountTerm(
    reaction_rule = rxn_SERCA_y2y1f
)

count_rxn_SERCA_y2y1f_World = m.Count(
    name = 'rxn_SERCA_y2y1f_World',
    expression = cterm_count_rxn_SERCA_y2y1f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y2y1f_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA_y2y1r = m.CountTerm(
    reaction_rule = rxn_SERCA_y2y1r
)

count_rxn_SERCA_y2y1r_World = m.Count(
    name = 'rxn_SERCA_y2y1r_World',
    expression = cterm_count_rxn_SERCA_y2y1r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y2y1r_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA_y1y0f = m.CountTerm(
    reaction_rule = rxn_SERCA_y1y0f
)

count_rxn_SERCA_y1y0f_World = m.Count(
    name = 'rxn_SERCA_y1y0f_World',
    expression = cterm_count_rxn_SERCA_y1y0f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y1y0f_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA_y1y0r = m.CountTerm(
    reaction_rule = rxn_SERCA_y1y0r
)

count_rxn_SERCA_y1y0r_World = m.Count(
    name = 'rxn_SERCA_y1y0r_World',
    expression = cterm_count_rxn_SERCA_y1y0r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_y1y0r_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA_x2y2f = m.CountTerm(
    reaction_rule = rxn_SERCA_x2y2f
)

count_rxn_SERCA_x2y2f_World = m.Count(
    name = 'rxn_SERCA_x2y2f_World',
    expression = cterm_count_rxn_SERCA_x2y2f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_x2y2f_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA_x2y2r = m.CountTerm(
    reaction_rule = rxn_SERCA_x2y2r
)

count_rxn_SERCA_x2y2r_World = m.Count(
    name = 'rxn_SERCA_x2y2r_World',
    expression = cterm_count_rxn_SERCA_x2y2r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA_x2y2r_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

count_SERCA_flux_World = m.Count(
    name = 'SERCA_flux_World',
    expression = cterm_count_rxn_SERCA_y2y1f + cterm_count_rxn_SERCA_y1y0f - cterm_count_rxn_SERCA_y2y1r - cterm_count_rxn_SERCA_y1y0r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/SERCA_flux_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_IP3_species = m.CountTerm(
    species_pattern = m.Complex('IP3')
)

count_IP3_World = m.Count(
    name = 'IP3_World',
    expression = cterm_count_IP3_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/IP3_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_mGluR_Glu_species = m.CountTerm(
    species_pattern = m.Complex('mGluR_Glu', orientation = m.Orientation.UP)
)

count_mGluR_Glu_World = m.Count(
    name = 'mGluR_Glu_World',
    expression = cterm_count_mGluR_Glu_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/mGluR_Glu_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_mGluR_Glu2_species = m.CountTerm(
    species_pattern = m.Complex('mGluR_Glu2', orientation = m.Orientation.UP)
)

count_mGluR_Glu2_World = m.Count(
    name = 'mGluR_Glu2_World',
    expression = cterm_count_mGluR_Glu2_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/mGluR_Glu2_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Gq_GTP_species = m.CountTerm(
    species_pattern = m.Complex('Gq_GTP', orientation = m.Orientation.UP)
)

count_Gq_GTP_World = m.Count(
    name = 'Gq_GTP_World',
    expression = cterm_count_Gq_GTP_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Gq_GTP_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_PLC_Ca_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca', orientation = m.Orientation.UP)
)

count_PLC_Ca_World = m.Count(
    name = 'PLC_Ca_World',
    expression = cterm_count_PLC_Ca_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_PLC_GqGTP_species = m.CountTerm(
    species_pattern = m.Complex('PLC_GqGTP', orientation = m.Orientation.UP)
)

count_PLC_GqGTP_World = m.Count(
    name = 'PLC_GqGTP_World',
    expression = cterm_count_PLC_GqGTP_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_GqGTP_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_PLC_Ca_GqGTP_species = m.CountTerm(
    species_pattern = m.Complex('PLC_Ca_GqGTP', orientation = m.Orientation.UP)
)

count_PLC_Ca_GqGTP_World = m.Count(
    name = 'PLC_Ca_GqGTP_World',
    expression = cterm_count_PLC_Ca_GqGTP_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/PLC_Ca_GqGTP_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_R14 = m.CountTerm(
    reaction_rule = rxn_R14
)

count_rxn_R14_World = m.Count(
    name = 'rxn_R14_World',
    expression = cterm_count_rxn_R14,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_R14_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_R15 = m.CountTerm(
    reaction_rule = rxn_R15
)

count_rxn_R15_World = m.Count(
    name = 'rxn_R15_World',
    expression = cterm_count_rxn_R15,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_R15_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_R16 = m.CountTerm(
    reaction_rule = rxn_R16
)

count_rxn_R16_World = m.Count(
    name = 'rxn_R16_World',
    expression = cterm_count_rxn_R16,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_R16_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_Gq_act1 = m.CountTerm(
    reaction_rule = rxn_Gq_act1
)

count_rxn_Gq_act1_World = m.Count(
    name = 'rxn_Gq_act1_World',
    expression = cterm_count_rxn_Gq_act1,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_Gq_act1_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_Gq_act2 = m.CountTerm(
    reaction_rule = rxn_Gq_act2
)

count_rxn_Gq_act2_World = m.Count(
    name = 'rxn_Gq_act2_World',
    expression = cterm_count_rxn_Gq_act2,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_Gq_act2_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_VSCC = m.CountTerm(
    reaction_rule = rxn_VSCC
)

count_rxn_VSCC_World = m.Count(
    name = 'rxn_VSCC_World',
    expression = cterm_count_rxn_VSCC,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_VSCC_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_NMDAR = m.CountTerm(
    reaction_rule = rxn_NMDAR
)

count_rxn_NMDAR_World = m.Count(
    name = 'rxn_NMDAR_World',
    expression = cterm_count_rxn_NMDAR,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_NMDAR_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_PMCA = m.CountTerm(
    reaction_rule = rxn_PMCA
)

count_rxn_PMCA_World = m.Count(
    name = 'rxn_PMCA_World',
    expression = cterm_count_rxn_PMCA,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_PMCA_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_PMCA_leak = m.CountTerm(
    reaction_rule = rxn_PMCA_leak
)

count_rxn_PMCA_leak_World = m.Count(
    name = 'rxn_PMCA_leak_World',
    expression = cterm_count_rxn_PMCA_leak,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_PMCA_leak_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_NCX = m.CountTerm(
    reaction_rule = rxn_NCX
)

count_rxn_NCX_World = m.Count(
    name = 'rxn_NCX_World',
    expression = cterm_count_rxn_NCX,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_NCX_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_NCX_leak = m.CountTerm(
    reaction_rule = rxn_NCX_leak
)

count_rxn_NCX_leak_World = m.Count(
    name = 'rxn_NCX_leak_World',
    expression = cterm_count_rxn_NCX_leak,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_NCX_leak_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2Null = m.CountTerm(
    reaction_rule = Ca2Null
)

count_Ca2Null_World = m.Count(
    name = 'Ca2Null_World',
    expression = cterm_count_Ca2Null,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2Null_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA1f = m.CountTerm(
    reaction_rule = rxn_SERCA1f
)

count_rxn_SERCA1f_World = m.Count(
    name = 'rxn_SERCA1f_World',
    expression = cterm_count_rxn_SERCA1f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA1f_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA1r = m.CountTerm(
    reaction_rule = rxn_SERCA1r
)

count_rxn_SERCA1r_World = m.Count(
    name = 'rxn_SERCA1r_World',
    expression = cterm_count_rxn_SERCA1r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA1r_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA2f = m.CountTerm(
    reaction_rule = rxn_SERCA2f
)

count_rxn_SERCA2f_World = m.Count(
    name = 'rxn_SERCA2f_World',
    expression = cterm_count_rxn_SERCA2f,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA2f_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_SERCA2r = m.CountTerm(
    reaction_rule = rxn_SERCA2r
)

count_rxn_SERCA2r_World = m.Count(
    name = 'rxn_SERCA2r_World',
    expression = cterm_count_rxn_SERCA2r,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/rxn_SERCA2r_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_CaBm_species = m.CountTerm(
    species_pattern = m.Complex('CaBm')
)

count_CaBm_World = m.Count(
    name = 'CaBm_World',
    expression = cterm_count_CaBm_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/CaBm_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Ca2_ER_species = m.CountTerm(
    species_pattern = m.Complex('Ca2_ER')
)

count_Ca2_ER_World = m.Count(
    name = 'Ca2_ER_World',
    expression = cterm_count_Ca2_ER_species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Ca2_ER_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_Orai_ps_s_O_pe__species = m.CountTerm(
    species_pattern = m.Complex('Orai(s~O)', orientation = m.Orientation.UP)
)

count_Orai_open_World = m.Count(
    name = 'Orai_open_World',
    expression = cterm_count_Orai_ps_s_O_pe__species,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Orai_open_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

cterm_count_rxn_Orai_flux = m.CountTerm(
    reaction_rule = rxn_Orai_flux
)

count_Orai_flux_World = m.Count(
    name = 'Orai_flux_World',
    expression = cterm_count_rxn_Orai_flux,
    file_name = './react_data/seed_' + str(SEED).zfill(5) + '/Orai_flux_World.dat',
    every_n_timesteps = 1e-5/1e-7
)

# ---- create observables object and add components ----

observables = m.Observables()
observables.add_count(count_Ca2_Mushroom_transparent)
observables.add_count(count_Ca2_World)
observables.add_count(count_CaBm_Mushroom_transparent)
observables.add_count(count_CaBf_World)
observables.add_count(count_Bf_Mushroom_transparent)
observables.add_count(count_Bm_Mushroom_transparent)
observables.add_count(count_VSCC_World)
observables.add_count(count_NMDAR_World)
observables.add_count(count_PMCA1_World)
observables.add_count(count_NCX1_World)
observables.add_count(count_Ca2_Spine_base)
observables.add_count(count_Ca2_cylinder_side1)
observables.add_count(count_Ca2_cylinder_side2)
observables.add_count(count_Ca2_head_neck)
observables.add_count(count_Ca2_SA)
observables.add_count(count_Ca2_ER_SA)
observables.add_count(count_RyR_O_World)
observables.add_count(count_Ca2_Mushroom_dendrite)
observables.add_count(count_IP3R_open_World)
observables.add_count(count_IP3R_total_World)
observables.add_count(count_IP3R_s1_110_World)
observables.add_count(count_IP3R_s2_110_World)
observables.add_count(count_IP3R_s3_110_World)
observables.add_count(count_IP3R_flux_World)
observables.add_count(count_RyR_flux_f_World)
observables.add_count(count_RyR_flux_r_World)
observables.add_count(count_RyR_flux_net_World)
observables.add_count(count_SERCA_leak_World)
observables.add_count(count_RyR_opening_World)
observables.add_count(count_rxn_SERCA_y2y1f_World)
observables.add_count(count_rxn_SERCA_y2y1r_World)
observables.add_count(count_rxn_SERCA_y1y0f_World)
observables.add_count(count_rxn_SERCA_y1y0r_World)
observables.add_count(count_rxn_SERCA_x2y2f_World)
observables.add_count(count_rxn_SERCA_x2y2r_World)
observables.add_count(count_SERCA_flux_World)
observables.add_count(count_IP3_World)
observables.add_count(count_mGluR_Glu_World)
observables.add_count(count_mGluR_Glu2_World)
observables.add_count(count_Gq_GTP_World)
observables.add_count(count_PLC_Ca_World)
observables.add_count(count_PLC_GqGTP_World)
observables.add_count(count_PLC_Ca_GqGTP_World)
observables.add_count(count_rxn_R14_World)
observables.add_count(count_rxn_R15_World)
observables.add_count(count_rxn_R16_World)
observables.add_count(count_rxn_Gq_act1_World)
observables.add_count(count_rxn_Gq_act2_World)
observables.add_count(count_rxn_VSCC_World)
observables.add_count(count_rxn_NMDAR_World)
observables.add_count(count_rxn_PMCA_World)
observables.add_count(count_rxn_PMCA_leak_World)
observables.add_count(count_rxn_NCX_World)
observables.add_count(count_rxn_NCX_leak_World)
observables.add_count(count_Ca2Null_World)
observables.add_count(count_rxn_SERCA1f_World)
observables.add_count(count_rxn_SERCA1r_World)
observables.add_count(count_rxn_SERCA2f_World)
observables.add_count(count_rxn_SERCA2r_World)
observables.add_count(count_CaBm_World)
observables.add_count(count_Ca2_ER_World)
observables.add_count(count_Orai_open_World)
observables.add_count(count_Orai_flux_World)
