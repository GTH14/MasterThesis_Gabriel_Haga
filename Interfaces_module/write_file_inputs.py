def write_file_inputs(file_type, dict_config, *geom_file_name):
# This function reads a dictionary containing the configuration parameters of DUST file input (pre, solver, post, geometry, reference)
# input:
# - file_type (string): contains the type of input file (pre, solver, post, geo, reference)
# - dict_config (dictionary): contains as items the parameters of input file
# - (optional) geom_file_name: 
#
# output: dust_pre.in: 
# - file used as input file to run DUST executables correctly
	file_dict = {"pre": "dust_pre", "solver": "dust", "post": "dust_post", "geom" : f"{geom_file_name}"}
	if file_type == "geom" and len(geom_file_name) == 0:
		aux = dict_config["mesh_file"]
		aux, ignore1, ignore2 = aux.partition(".")
		f = open(f"{aux}.in", "w")
	else:
		f = open(f"{file_dict[file_type]}.in", "w")
	for opt in dict_config:
		if dict_config[opt] == "":
			continue
		f.write(f"{opt} = {dict_config[opt]} \n")
