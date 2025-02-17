import os
import numpy as np
from matplotlib import pyplot as plt
from time import time 
#from mpl_toolkits.mplot3d import axes3d
run_dir = '/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/01_Chord_study_results/'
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
def set_axes_equal(ax):
    """
    Make axes of 3D plot have equal scale so that spheres appear as spheres,
    cubes as cubes, etc.

    Input
      ax: a matplotlib axis, e.g., as output from plt.gca().
    """

    x_limits = ax.get_xlim3d()
    y_limits = ax.get_ylim3d()
    z_limits = ax.get_zlim3d()

    x_range = abs(x_limits[1] - x_limits[0])
    x_middle = np.mean(x_limits)
    y_range = abs(y_limits[1] - y_limits[0])
    y_middle = np.mean(y_limits)
    z_range = abs(z_limits[1] - z_limits[0])
    z_middle = np.mean(z_limits)

    # The plot bounding box is a sphere in the sense of the infinity
    # norm, hence I call half the max range the plot radius.
    plot_radius = 0.5*max([x_range, y_range, z_range])

    ax.set_xlim3d([x_middle - plot_radius, x_middle + plot_radius])
    ax.set_ylim3d([y_middle - plot_radius, y_middle + plot_radius])
    ax.set_zlim3d([z_middle - plot_radius, z_middle + plot_radius])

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
n_elem_chord = 20
n_elem_blade = 20
mesh_params["number_points_radial"] = n_elem_blade
n_elem_chord0 = n_elem_chord
counter = 1
#modify_reference("./reference", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)
runtime_sim = []

results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies"
type_results = "Chord"
# =============================================================================
# Runs the loop to get the results for the convergence study first it is for 
# the chord elements
# =============================================================================
while np.min(mesh_params["chords"])/(n_elem_chord) > 0.014:
#while counter < 3:
    # Redefine the number of points chordwise
    mesh_params["number_points_chord"] = n_elem_chord
    # Recalculate the mesh and save the dat files which define it
    mesh_res, mesh_res_grid_format, connectivty_matrix = mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])
    
    ax = plt.figure().add_subplot(projection='3d')
    ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
    ax.set_box_aspect([1.0, 1.0, 1.0])
    set_axes_equal(ax)
#    solver_folder = results_folder+"/Chord_results_final/dust_out_"+str(counter)
#    if not(os.path.isdir(solver_folder)):
#        os.mkdir(solver_folder)
#    dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
#    write_file_inputs("solver", dict_solver)
#
#    post_folder = results_folder+"/Chord_results_final/dust_post_out"+str(counter)
#    if not(os.path.isdir(post_folder)):
#        os.mkdir(post_folder)
#    
#    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
#    dict_post["Data name information"]["basename"] = post_folder+"/post"
#    dict_post["analysis"]["name"] = "visual_pressure_mesh"+str(counter)
#    dict_post["analysis1"]["name"] = "dat_loads_base_"+str(counter)
#    write_file_inputs("post", dict_post)
#    
#    t0 = time()
#    interface(options = "all", pc_id = "htcuda150") 
#    t1 = time()
#    
#    runtime_sim.append(t1 - t0)
#    
    counter += 1
    n_elem_chord += 4
    
plt.show()
#print(f"Runtime for the chord simulation was : {runtime_sim})")
#np.savetxt("Runtime_chord.txt", runtime_sim)
#
## =============================================================================
## Simulation for the wake box
## =============================================================================
#n_elem_blade = 40
#box_scale = 4
#box_scale0 = box_scale
#counter = 1
#
#
#mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])
#modify_reference("./reference", dict_reference)
#write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
#write_file_inputs("pre", dict_pre)
#runtime_sim_box = []
#
#results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies"
#type_results = "Chord"
## =============================================================================
## Runs the loop to get the results for the convergence study first it is for 
## the chord elements
## =============================================================================
#while box_scale > 1.5:
##while counter < 3:
#    # Redefine the number of points chordwise
#    # Recalculate the mesh and save the dat files which define it
#    
#    solver_folder = results_folder+"/Box_particles_results/dust_out_"+str(counter)
#    if not(os.path.isdir(solver_folder)):
#        os.mkdir(solver_folder)
#        
#    dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
#    box_dimension = box_scale*mesh_params["total_radius"]*np.array([1,1,1])
#    dict_solver["wake_parameters"]["particles_box_min"] = '(/'+str((-box_dimension).tolist())[1:-2]+'/)'
#    dict_solver["wake_parameters"]["particles_box_max"] = '(/'+str(box_dimension.tolist())[1:-2]+'/)'
#    
#    write_file_inputs("solver", dict_solver)
#    
#    post_folder = results_folder+"/Box_particles_results/dust_post_out"+str(counter)
#    if not(os.path.isdir(post_folder)):
#        os.mkdir(post_folder)
#    
#    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
#    dict_post["Data name information"]["basename"] = post_folder+"/post"
#    dict_post["analysis"]["name"] = "visual_pressure_mesh"+str(counter)
#    dict_post["analysis1"]["name"] = "dat_loads_base_"+str(counter)
#    write_file_inputs("post", dict_post)
#    
#    t0 = time()
#    interface(options = "all", pc_id="htcuda150") 
#    t1 = time()
#    
#    runtime_sim_box.append(t1-t0)
#    print(t1-t0)    
#
##    plt.legend()
##    
#    counter += 1
#    box_scale -= 0.25
#
#print(f"Runtime for the box particle simulation was : {runtime_sim_box}")
#np.savetxt("Runtime_box.txt", runtime_sim_box)
