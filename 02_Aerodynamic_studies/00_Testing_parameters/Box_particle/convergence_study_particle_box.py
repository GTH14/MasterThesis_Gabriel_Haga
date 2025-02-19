import os
import numpy as np
from matplotlib import pyplot as plt
from time import time 
#from mpl_toolkits.mplot3d import axes3d
#run_dir = '/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/00_Testing_parameters'
#current_dir = os.getcwd()
#if current_dir != run_dir:
#    os.chdir(run_dir)
#        
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition_box import dict_pre, dict_solver, dict_post, dict_reference, mesh_params, dict_geo
#from dictionaries_definition import *
from mesh_main import mesh_files

def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []

# =============================================================================
# Create folder
# =============================================================================
results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/02_Box_particle/01_Simulation"
input_files_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/02_Box_particle/00_Input_files"
if not(os.path.isdir(input_files_folder)):
    os.mkdir(input_files_folder)
    


# =============================================================================
# Create mesh, then input files
# =============================================================================

modify_reference("./reference", dict_reference, input_files_folder)

box_scale = 4
box_scale0 = box_scale
counter = 1

mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"], input_files_folder)
modify_reference("./reference", dict_reference,input_files_folder)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo, input_files_folder)
write_file_inputs("pre", dict_pre,input_files_folder)
runtime_sim = []

# =============================================================================
# Runs the loop to get the results for the convergence study first it is for 
# the chord elements
# =============================================================================
while box_scale > 2:
#while counter < 3:
    # Redefine the number of points chordwise
    # Recalculate the mesh and save the dat files which define it
    
    solver_folder = results_folder+"/dust_out_"+str(counter)
    if not(os.path.isdir(solver_folder)):
        os.mkdir(solver_folder)
    dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
    box_dimension = box_scale*mesh_params["total_radius"]*np.array([1,1,0.3])
    dict_solver["wake_parameters"]["particles_box_min"] = '(/'+str((-box_dimension).tolist())[1:-2]+'/)'
    dict_solver["wake_parameters"]["particles_box_max"] = '(/'+str(box_dimension.tolist())[1:-2]+'/)'
    
    write_file_inputs("solver", dict_solver, input_files_folder)
    
    post_folder = results_folder+"/dust_post_out"+str(counter)
    if not(os.path.isdir(post_folder)):
        os.mkdir(post_folder)
    
    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
    dict_post["Data name information"]["basename"] = post_folder+"/post"
    dict_post["analysis"]["name"] = "visual_pressure_mesh"+str(counter)
    dict_post["analysis1"]["name"] = "dat_loads_base_"+str(counter)
    write_file_inputs("post", dict_post, input_files_folder)
    
    t0 = time()
    interface(options = "all", pc_id="htcuda150", input_files_folder = input_files_folder) 
    t1 = time()
    
    runtime_sim.append(t1-t0)
    print(t1-t0)    
    np.savetxt(f"{results_folder}/runtime_save{str(counter)}.txt", runtime_sim)
#    plt.legend()
#    
    counter += 1
    box_scale -= 0.25

print(runtime_sim)