import os
import numpy as np
from matplotlib import pyplot as plt
from time import time        
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition_7A import dict_pre, dict_geo, dict_solver, dict_post, dict_reference
from mesh_main_7A import mesh_files
# =============================================================================
# Useful functions
# =============================================================================
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []
    
#def calculate_pitch_moment_section(sec_pos, file_path):
#    start_index = 3
#    data = open(file_path, 'r')
#    data = data.read().splitlines(True)
#    t0 = list(map(tryFloat, data[4].strip().split()))[0]
#    t1 = list(map(tryFloat, data[5].strip().split()))[0]
#    dt = t1 - t0
#    angle_increment = rot_rate*dt*180/np.pi
#    pitch_moment = np.zeros((1, ))
#    for line in data:
#        line_float = list(map(tryFloat, line.strip().split))
#        if len(line_float) < 5:
#            pressure = line_float[start_index:(start_index + 2*num_points_chord + 2)]
#            pressure = 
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
       "number_points_chord" : 20,
       "number_points_radial" : 20,
       "total_radius" : radius-offset_radial,
       "radial_section_pos" : [0, 0.6875, 0.875, 1],
       "offset_radial" : offset_radial
       }
twist_dist_first_reg = np.linspace(0,-4.57, int(300*(1.575-offset_radial)/(radius-offset_radial)))
twist_dist_secon_reg = np.linspace(-4.57,-3.55, int(300*(1.89-1.575)/(radius-offset_radial)))
twist_dist_third_reg = np.linspace(-3.55,-4.36, int(np.ceil(300*(radius-1.89)/(radius-offset_radial))))

twist_dist = np.concatenate((twist_dist_first_reg, twist_dist_secon_reg, twist_dist_third_reg))

# =============================================================================
# Create folder
# =============================================================================
results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies"
input_files_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/03_Comparison_7A/00_Input_file"
if not(os.path.isdir(input_files_folder)):
    os.mkdir(input_files_folder)
    
solver_folder = results_folder+"/03_Comparison_7A/dust_out_"
if not(os.path.isdir(solver_folder)):
    os.mkdir(solver_folder)

post_folder = results_folder+"/03_Comparison_7A/dust_post_out_2"
if not(os.path.isdir(post_folder)):
    os.mkdir(post_folder)


# =============================================================================
# Create mesh, then input files
# =============================================================================

dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
dict_post["Data name information"]["basename"] = post_folder+"/post"
#dict_post["analysis"]["name"] = "visual_pressure_mesh"
#dict_post["analysis1"]["name"] = "dat_loads_base_"

mesh_res, mesh_grid, connectivity = mesh_files(mesh_params, twist_dist, dict_geo["Mesh information"]["mesh_file"], input_files_folder)
modify_reference("./reference", dict_reference, input_files_folder)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo, input_files_folder)
write_file_inputs("pre", dict_pre, input_files_folder)
write_file_inputs("solver", dict_solver, input_files_folder)
write_file_inputs("post", dict_post, input_files_folder)

#ax = plt.figure().add_subplot(projection='3d')
#ax.plot_surface(mesh_grid[0], mesh_grid[1], mesh_grid[2])
#plt.show()
#t0 = time()
interface(options = "post", pc_id = "htcuda150", input_files_folder = input_files_folder) 
#t1 = time()

#print(t1-t0)
