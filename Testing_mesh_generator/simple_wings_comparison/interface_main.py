# from interface import interface
from write_file_inputs import write_file_inputs, modify_reference
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference
# Interface main script
# First define the dictionaries then create the files using the write_file_inputs function
# the required values for the dict are marked as r. Obs.: all the files should be written with its extension e.g.: .in or .h5


# Creating the input files
# modify_reference("References", dict_reference)
#write_file_inputs("geom", dict_geo)
write_file_inputs("pre", dict_pre)
write_file_inputs("solver", dict_solver)
write_file_inputs("post", dict_post)
# running the interface function
# interface()
