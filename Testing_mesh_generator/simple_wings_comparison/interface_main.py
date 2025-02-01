from write_file_inputs import write_file_inputs, modify_reference,interface,write_geom_file
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, mesh_params, dict_geo
#from dictionaries_definition import *
from mesh_main import mesh_files
# =============================================================================
#  Interface main script
# 
#  First define the dictionaries then create the files using the write_file_inputs function
#  the required values for the dict are marked as r. Obs.: all the files should be written with its extension e.g.: .in or .h5
# =============================================================================

# =============================================================================
# Creating the mesh files (.dat)
# =============================================================================

mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])
## =============================================================================
##  Creating the input files
## =============================================================================
modify_reference("./Testing_mesh_generator/simple_wings_comparison/References", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)
write_file_inputs("solver", dict_solver)
write_file_inputs("post", dict_post)
## =============================================================================
##  Running the interface function
## =============================================================================
interface()
