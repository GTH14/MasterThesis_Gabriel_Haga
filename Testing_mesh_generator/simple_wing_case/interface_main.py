import os

run_dir = '/home/HT/ge92sos/master_thesis_gabriel_haga/Testing_mesh_generator/simple_wing_case'
current_dir = os.getcwd()
if current_dir != run_dir:
    os.chdir(run_dir)
    
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, mesh_params, dict_geo
#from dictionaries_definition import *
from mesh_main import mesh_files
from auxiliary_functions import verify_te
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

te_tchickness = verify_te(mesh_res_grid_format)
## =============================================================================
##  Creating the input files
## =============================================================================
modify_reference("./References", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)
write_file_inputs("solver", dict_solver)
write_file_inputs("post", dict_post)
## =============================================================================
##  Running the interface function
## =============================================================================
interface(options = "solver")

