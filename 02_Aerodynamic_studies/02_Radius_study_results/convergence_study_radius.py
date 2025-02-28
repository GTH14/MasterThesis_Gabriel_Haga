import os
import numpy as np
from matplotlib import pyplot as plt
from time import time
#from mpl_toolkits.mplot3d import axes3d
        
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, mesh_params, dict_geo
#from dictionaries_definition import *
from mesh_main import mesh_files
#from package_mesh import write_file_inputs as wt
#from 01_Mesh_generator.00_Codes import dictionaries_definition
#from 01_Mesh_generator.00_Codes import mesh_main


def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []

#from auxiliary_functions import verify_te
# =============================================================================
#  Interface main script
# 
#  First define the dictionaries then create the files using the write_file_inputs function
#  the required values for the dict are marked as r. Obs.: all the files should be written with its extension e.g.: .in or .h5
# =============================================================================

# =============================================================================
# Starting parameters
# Writes the pre and solver input files since they did not change
# =============================================================================
n_elem_radius= 28
counter = 1
modify_reference("./reference", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)
runtime_list = []

print(f"simulation with"+str(mesh_params['number_points_chord'])+"chordwise}")
results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/Test_MultiThreads"
# =============================================================================
# Runs the loop to get the results for the convergence study first it is for 
# the radius elements
# =============================================================================
while np.min(mesh_params["total_radius"])/n_elem_radius > 0.034:
    # Redefine the number of points chordwise
    mesh_params["number_points_radial"] = n_elem_radius
    # Recalculate the mesh and save the dat files which define it
    mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])
    
    solver_folder = results_folder+"/dust_out_"+str(counter)
    if not(os.path.isdir(solver_folder)):
        os.mkdir(solver_folder)
    dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
    write_file_inputs("solver", dict_solver)

    post_folder = results_folder+"/dust_post_out_2"+str(counter)
    if not(os.path.isdir(post_folder)):
        os.mkdir(post_folder)
    
    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
    dict_post["Data name information"]["basename"] = post_folder+"/post"
    dict_post["analysis"]["name"] = "visual_pressure_mesh"+str(counter)
    dict_post["analysis1"]["name"] = "dat_loads_base_"+str(counter)
    
    write_file_inputs("post", dict_post)
    
    t0 = time()
    interface(options = "all", pc_id = "htcuda150") 
    t1 = time()
    runtime_list.append(t1-t0)
    
    print(t1-t0)
    counter_str = str(counter)
    np.savetxt(f"runtime_{counter_str}.txt", runtime_list)
    counter += 1
    n_elem_radius += 2

print(runtime_list)
