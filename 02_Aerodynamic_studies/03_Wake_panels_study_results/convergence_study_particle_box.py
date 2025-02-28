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
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, mesh_params, dict_geo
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

    


# =============================================================================
# Create mesh, then input files
# =============================================================================


rot_rate = 62.831853
angle_step = 5
n_rotations = 4

box_scale = 5
box_scale0 = box_scale
counter = 1

runtime_sim = []

results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/02_Box_particle/02_Trial_x"
# =============================================================================
# Runs the loop to get the results for the convergence study first it is for 
# the chord elements
# =============================================================================
while box_scale > 2:
#while counter < 3:
    time_step = angle_step/(62.831853*180/np.pi)
    n_sim = 360*n_rotations/angle_step
    
    box_max = [box_scale, 10, 10]
    box_min = [-box_scale, -10, -10]
    # Redefine the number of points chordwise
    # Recalculate the mesh and save the dat files which define it
    
    solver_folder = results_folder+"/dust_out_"+str(counter)
    post_folder = results_folder+"/dust_post_out_"+str(counter)
    input_folder = results_folder+"/input_folder"+str(counter)

    if not(os.path.isdir(solver_folder)):
        os.mkdir(solver_folder)
        
    if not(os.path.isdir(post_folder)):
        os.mkdir(post_folder)
      
    if not(os.path.isdir(input_folder)):
        os.mkdir(input_folder)
    dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
    dict_solver["time_parameters"]["tend"] = str(n_sim*time_step)
    dict_solver["time_parameters"]["dt"] = str(time_step)
    dict_solver["time_parameters"]["dt_out"] = str(time_step)
    dict_solver["wake_parameters"]["particles_box_min"] = "(/"+str(box_min)[1:-1]+"/)"
    dict_solver["wake_parameters"]["particles_box_max"] = "(/"+str(box_max)[1:-1]+"/)"
    
    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
    dict_post["Data name information"]["basename"] = post_folder+"/post"
    dict_post["analysis"]["name"] = "visual_pressure_mesh"+str(counter)
    dict_post["analysis1"]["name"] = "dat_loads_base_"+str(counter)
    
    for name in dict_post:
        if "analysis" in name:
            dict_post[name]["end_res"] = str(int(n_sim+1))
    
    
    mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"], input_folder)
    modify_reference("reference", dict_reference, input_folder)
    write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo, input_folder)
    write_file_inputs("pre", dict_pre,input_folder)
    write_file_inputs("solver", dict_solver, input_folder)
    write_file_inputs("post", dict_post,input_folder)
    
    t0 = time()
    interface(options = "all", pc_id = "htcuda180", input_files_folder=input_folder) 
    t1 = time()
    
    runtime_sim.append(t1-t0)
    print(t1-t0)    
    np.savetxt(f"{results_folder}/runtime_save{str(counter)}.txt", runtime_sim)
#    plt.legend()
#    
    counter += 1
    box_scale -= 0.5

print(runtime_sim)