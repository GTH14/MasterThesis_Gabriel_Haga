import os
import numpy as np
from matplotlib import pyplot as plt
#from mpl_toolkits.mplot3d import axes3d
run_dir = '/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/00_Testing_parameters'
current_dir = os.getcwd()
if current_dir != run_dir:
    os.chdir(run_dir)
        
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
n_elem_chord = 30
counter = 3
modify_reference("./reference", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)

results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies"
type_results = "Chord"
# =============================================================================
# Runs the loop to get the results for the convergence study first it is for 
# the chord elements
# =============================================================================
while np.min(mesh_params["chords"])/(n_elem_chord) > 0.005:
#while counter < 3:
    # Redefine the number of points chordwise
    mesh_params["number_points_chord"] = n_elem_chord
    # Recalculate the mesh and save the dat files which define it
    mesh, mesh_grid, connec = mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])
    
    solver_folder = results_folder+"/00_Forward_flight/00_Chord_results/dust_out_"+str(counter)
    if not(os.path.isdir(solver_folder)):
        os.mkdir(solver_folder)
    dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
    write_file_inputs("solver", dict_solver)

    post_folder = results_folder+"/00_Forward_flight/00_Chord_results/dust_post_out"+str(counter)
    if not(os.path.isdir(post_folder)):
        os.mkdir(post_folder)
    
    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
    dict_post["Data name information"]["basename"] = post_folder+"/post"
    dict_post["analysis"]["name"] = "visual_pressure_mesh"+str(counter)
    dict_post["analysis1"]["name"] = "dat_loads_base_"+str(counter)
    write_file_inputs("post", dict_post)
    interface(options = "all") 
    
    post_file = post_folder+"/post"+"_"+dict_post["analysis1"]["name"]+".dat"
    timesteps = int(dict_post["analysis"]["end_res"])
    force_matrix = np.zeros((timesteps,3))
    moment_matrix = np.zeros((timesteps,3))
    f = open(post_file, "r")
    info = f.read().splitlines(True)
    index = 0
    for line in info[4:-2]:
        line_float = list(map(tryFloat, line.strip().split()))
        force_matrix[index,:] = line_float[1:4]
        moment_matrix[index,:] = line_float[4:7]
        index += 1
#        
    plt.figure(1)
    plt.plot(np.arange(1,timesteps+1, 1), force_matrix[:,0], label=f"Fx n_elem: {n_elem_chord}")
    plt.legend()
    plt.figure(2)
    plt.plot(np.arange(1,timesteps+1, 1), force_matrix[:,1], label=f"Fy n_elem: {n_elem_chord}")
    plt.legend()
    plt.figure(3)
    plt.plot(np.arange(1,timesteps+1, 1), force_matrix[:,2], label=f"Fz n_elem: {n_elem_chord}")
    plt.legend()
        
    plt.figure(4)
    plt.plot(np.arange(1,timesteps+1, 1), moment_matrix[:,0], label=f"Mx n_elem: {n_elem_chord}")
    plt.legend()
    plt.figure(5)
    plt.plot(np.arange(1,timesteps+1, 1), moment_matrix[:,1], label=f"My n_elem: {n_elem_chord}")
    plt.legend()
    plt.figure(6)
    plt.plot(np.arange(1,timesteps+1, 1), moment_matrix[:,2], label=f"Mz n_elem: {n_elem_chord}")
    plt.legend()
    
    counter += 1
    n_elem_chord += 4
#counter = 31
#n_elem_chord = 32
#force_matrix = np.zeros((counter,3))
#moment_matrix = np.zeros((counter,3))
#
#for index in range(1,counter+1):
#    post_file = "/home/HT/ge92sos/Results/dust_post_out"+str(index)+"/post_dat_loads_base_"+str(index)+".dat"
#    f = open(post_file, "r")
#    info = f.read().splitlines(True)
#    last_line = info[-2]
#    last_line_float = list(map(tryFloat, last_line.strip().split()))
#    force_matrix[index-1, :] = last_line_float[1:4]
#    moment_matrix[index-1, :] = last_line_float[4:7]
    
#plt.figure(1)
#plt.plot(np.arange(2,n_elem_chord+1, 1), force_matrix[:,0])
#plt.figure(2)
#plt.plot(np.arange(2,n_elem_chord+1, 1), force_matrix[:,1])
#plt.figure(3)
#plt.plot(np.arange(2,n_elem_chord+1, 1), force_matrix[:,2])
#    
#plt.figure(4)
#plt.plot(np.arange(2,n_elem_chord+1, 1), moment_matrix[:,0])
#plt.figure(5)
#plt.plot(np.arange(2,n_elem_chord+1, 1), moment_matrix[:,1])
#plt.figure(6)
#plt.plot(np.arange(2,n_elem_chord+1, 1), moment_matrix[:,2])
#
#plt.savefig()
#plt.show(False)  