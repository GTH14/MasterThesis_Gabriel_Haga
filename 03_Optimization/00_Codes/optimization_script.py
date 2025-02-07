import os
import datetime as dt
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np        
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file, add_user_variables
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, mesh_params, dict_geo
from auxiliary_functions import verify_te
#from dictionaries_definition import *
from mesh_main import mesh_files

# =============================================================================
# Header of the optimization script
# First define the variables and conditions of the simulation
# =============================================================================
starting_time = dt.datetime.now().strftime("%Y-%m-%d %H_%M_%S")
user_defined = {
        "u_inf" : "(/110, 0, 0/)",
        "P_inf" : "101325.0",
        "a_inf" : "340.0",
        "mu_inf" : "0.000018",
        "rho_inf" : "1.225",
        "rot_rate" : "62",
        "inclination" : 10,
        "n_blades" : 2,
        "results_dir_solver" : os.path.join("/home/HT/ge92sos/Results/solver_", starting_time),
        "results_dir_post" : os.path.join("/home/HT/ge92sos/Results/post_", starting_time),
        "results_dir_optimization" : os.path.join("/home/HT/ge92sos/Results/oprtimization_", starting_time)
        }

for var in user_defined:
    if "results" in var:
        os.makedirs(user_defined[var], exist_ok=True)
        print(f"Created a folder for {var}: {user_defined[var]}")
        
        
dict_pre, dict_solver, dict_post, dict_reference = add_user_variables(
        user_defined, dict_pre, dict_solver, dict_post, dict_reference)

mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])

modify_reference("./reference", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)
write_file_inputs("solver", dict_solver)
write_file_inputs("post", dict_post)
