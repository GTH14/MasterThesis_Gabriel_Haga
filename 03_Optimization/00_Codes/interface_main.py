import os
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np
run_dir = '/home/HT/ge92sos/master_thesis_gabriel_haga/01_Mesh_generator/01_Testing_mesh_generator/blade_case/code_results'
current_dir = os.getcwd()
if current_dir != run_dir:
    os.chdir(run_dir)
        
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, mesh_params, dict_geo
from auxiliary_functions import verify_te
#from dictionaries_definition import *
from mesh_main import mesh_files
#from auxiliary_functions import verify_te

# =============================================================================
# Directory and folder define
# =============================================================================
#
#save_dir = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/_results"
#
#solver_folder = "dust_out"
#solver_files = "sim"
#
#post_folder = "dust_post_out"
#post_files = "post"
#
#if not(os.path.isdir(save_dir+"/"+solver_folder)):
#    os.mkdir(save_dir+"/"+solver_folder)
#if not(os.path.isdir(save_dir+"/"+post_folder)):
#    os.mkdir(save_dir+"/"+post_folder)


# =============================================================================
# Putting in the basename of the dictionaries (solver and post)
# =============================================================================
#dict_solver["execution_parameters"]["basename"] = (save_dir+"/" + solver_folder
#           + "/" + solver_files)
#
#dict_post["Data name information"]["data_basename"] = (save_dir + "/" + 
#         solver_folder + "/" + solver_files)
#
#dict_post["Data name information"]["basename"] = (save_dir+"/" + post_folder + 
#         "/" + post_files)
#    

# =============================================================================
#  Interface main script
# 
#  First define the dictionaries then create the files using the write_file_inputs function
#  the required values for the dict are marked as r. Obs.: all the files should be written with its extension e.g.: .in or .h5
# =============================================================================

# =============================================================================
# Creating the mesh files (.dat) 
# =============================================================================

mesh_res, mesh_res_grid_format, connectivty_matrix = mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])


#ax = plt.figure().add_subplot(projection='3d')
#ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#ax.set_aspect("equal")
#te_thickness, te_thickness_real, y_direction= verify_te(mesh_res_grid_format)
#plt.figure(2)
#plt.plot(y_direction, te_thickness_real)
#plt.figure(3)
#plt.plot(np.diff(y_direction))
## =============================================================================
##  Creating the input files
## =============================================================================
modify_reference("./reference", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)
write_file_inputs("solver", dict_solver)
write_file_inputs("post", dict_post)
## =============================================================================
##  Running the interface function
## =============================================================================
interface(options = "pre") 

