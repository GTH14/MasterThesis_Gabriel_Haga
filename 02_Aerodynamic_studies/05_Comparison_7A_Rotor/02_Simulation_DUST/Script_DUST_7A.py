import os
import numpy as np
from matplotlib import pyplot as plt
from time import time        
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition_7A import *
from mesh_main import mesh_files
# =============================================================================
# Using the 7A rotor from Onera as Baseline to setting up the parameters
# =============================================================================
print("STARTING SIMULATION FOR 7A ROTOR FROM ONERA")
# Starting parameters to 7A rotor 
solidity = 0.084
radius = 2.1
offset_radial = 0.42
chord = (np.pi*(radius**2)*solidity)/(4*(radius))
mesh_params = {
       "chords" : [chord, chord],
       "sweeps" : [0, 0],
       "anhedral" : [0, 0],
       "airfoils_upper" : [[0.19686223,  0.47702609, -0.13478996,  0.70242524, 
                            -0.16258524, 0.45619176,  0.14372209, -0.10063132],
    
                           [0.19686223,  0.47702609, -0.13478996,  0.70242524, 
                            -0.16258524, 0.45619176,  0.14372209, -0.10063132],
                            
                           [ 0.17390889,  0.19507541,  0.13784468,  0.06941961,
                            0.28946327,-0.0445648 ,  0.32472266, -0.07867021],
                            
                           [ 0.17390889,  0.19507541,  0.13784468,  0.06941961,
                            0.28946327,-0.0445648 ,  0.32472266, -0.07867021]],
       "airfoils_lower" : [[-0.12307816, -0.011927  , -0.1832191 ,  0.07388046, 
                            -0.16568246,0.19901226, -0.44056924,  0.13391578,
                            -0.20942735, -0.05869374, -0.04224672],
                            
                           [-0.12307816, -0.011927  , -0.1832191 ,  0.07388046, 
                            -0.16568246,0.19901226, -0.44056924,  0.13391578,
                            -0.20942735, -0.05869374, -0.04224672],
                            
                           [-0.12692429,  0.03193788, -0.23701177,  0.10246665, 
                            -0.18590207, 0.26743394, -0.6414927 ,  0.44111789,
                            -0.46471667,  0.06036351, -0.0036544 ], 
                           [-0.12692429,  0.03193788, -0.23701177,  0.10246665, 
                            -0.18590207, 0.26743394, -0.6414927 ,  0.44111789,
                            -0.46471667,  0.06036351, -0.0036544 ]],
       "number_points_chord" : 40,
       "number_points_radial" : 50,
       "total_radius" : radius-offset_radial,
       "radial_section_pos" : [0, 0.6875, 0.875, 1],
       "offset_radial" : offset_radial
       }
twist_dist_first_reg = np.linspace(0,-4.57, int(300*(1.575-offset_radial)/(radius-offset_radial)))
twist_dist_secon_reg = np.linspace(-4.57,-3.55, int(300*(1.89-1.575)/(radius-offset_radial)))
twist_dist_third_reg = np.linspace(-3.55,-4.36, int(np.ceil(300*(radius-1.89)/(radius-offset_radial))))

twist_dist = np.concatenate((twist_dist_first_reg, twist_dist_secon_reg, twist_dist_third_reg))

results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies"

# Redefine the number of points chordwise
# Recalculate the mesh and save the dat files which define it
mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])


modify_reference("./reference", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)
runtime_list = [] 
solver_folder = results_folder+"/03_Comparison_7A/dust_out_"
if not(os.path.isdir(solver_folder)):
    os.mkdir(solver_folder)
dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
write_file_inputs("solver", dict_solver)

post_folder = results_folder+"/03_Comparison_7A/dust_post_out_2"
if not(os.path.isdir(post_folder)):
    os.mkdir(post_folder)

dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
dict_post["Data name information"]["basename"] = post_folder+"/post"
dict_post["analysis"]["name"] = "visual_pressure_mesh"
dict_post["analysis1"]["name"] = "dat_loads_base_"

write_file_inputs("post", dict_post)

t0 = time()
interface(options = "all", pc_id = "htcuda150") 
t1 = time()

print(t1-t0)
