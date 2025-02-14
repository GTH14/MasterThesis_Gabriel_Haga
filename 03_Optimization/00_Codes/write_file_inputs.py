#import fileinput
#import sys
import re
import subprocess
from scipy.spatial.transform import Rotation as R
import numpy as np
def interface(options):
# =============================================================================
#      interface() function runs the executables of DUST using the subprocess library after the input file creation
#      inputs:
#     - options: string
#         Defines which executables should be run
#      outputs: files with the solver and post-processing executables
# =============================================================================
  
    dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
    dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
    dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
#    dust_pre = "dust_pre"
#    dust = "dust"
#    dust_post = "dust_post"
    if options == "all":
        subprocess.run(dust_pre)
        subprocess.run(dust)
        subprocess.run(dust_post)
    elif options == "pre":
        subprocess.run(dust_pre)
    elif options == "solver":
        subprocess.run(dust)
    elif options == "post":
        subprocess.run(dust_post)

def write_file_inputs(file_type, dict_config):
# This function reads a dictionary containing the configuration parameters of 
# DUST file input (pre, solver, post, geometry, reference)
# input:
# - file_type (string): contains the type of input file (pre, solver, post)
# - dict_config (dictionary): contains as items the parameters of input file
#
# output: dust_pre.in: 
# - file used as input file to run DUST executables correctly
    file_dict = {"pre": "dust_pre", "solver": "dust", "post": "dust_post"}
    f = open(f"{file_dict[file_type]}.in", "w")
        
    for head_sec in dict_config:
        wrote_something = False
        if "analysis" in head_sec:
            wrote_something = True
            f.write(f"! Analysis definitions \n")
            f.write(f"analysis" + "= { \n")
            analysis_var = dict_config[head_sec]
            for opt_analysis in analysis_var:
                if analysis_var[opt_analysis] == "":
                    continue
                f.write(f"{opt_analysis} = {analysis_var[opt_analysis]} \n")
            f.write("}"+ "\n")
            if (analysis_var["type"] != "integral_loads" and 
                analysis_var["type"] != "aeroacoustics"):
                f.write(f"! Analysis definitions \n")
                f.write(f"analysis" + "= { \n")
                for opt_analysis in analysis_var:
                    if analysis_var[opt_analysis] == "":
                        continue
                    elif opt_analysis == "wake":
                        f.write(f"{opt_analysis} = F \n")
                    elif opt_analysis == "name":
                        f.write(f"{opt_analysis} = {analysis_var[opt_analysis]}_no_wake \n")
                    else:
                        f.write(f"{opt_analysis} = {analysis_var[opt_analysis]} \n")
                f.write("}"+ "\n")
                
        else:
            wrote_header = False
            for opt in dict_config[head_sec]:
                current_sec = dict_config[head_sec]
                if current_sec[opt] == "":
                    continue
                elif not(wrote_header):
                    wrote_header = True
                    f.write(f"! {head_sec} \n")
                    f.write(f"{opt} = {current_sec[opt]} \n")
                    wrote_something = True
                else:
                    f.write(f"{opt} = {current_sec[opt]} \n")
        if wrote_something:
            f.write("\n")
            
def write_geom_file(geom_name, dict_config):
    f = open(f"{geom_name}", "w")
    for head_sec in dict_config:
        f.write(f"! {head_sec} \n")
        for opt in dict_config[head_sec]:
            current_sec = dict_config[head_sec]
            if current_sec[opt] == "":
                continue
            f.write(f"{opt} = {current_sec[opt]} \n")

def modify_reference(name_file, dict_config):
# This function reads and rewrite the reference input file with modified params   
# input:
# - name_file (string): reference input file name 
# - dict_config (dictionary): dictionary containing the parameter names and the
# new value for these parameters    
# output:
# - rewritten file with new parameter values
    file = open(f"{name_file}.in", "r")
    fileread = file.read()
    for opt in dict_config:
        fileread = re.sub(opt+" = .*", f"{opt} = {dict_config[opt]}", fileread)
    file = open(f"{name_file}.in", "w")       
    file.write(fileread)
    
def add_user_variables(user_var, dict_pre, dict_solver, dict_post, dict_ref):
# =============================================================================
# Configure the dictionaries based on the user-defined variables
#    Inputs:
#        -user_var : dict
#            Contains the configuration defined by the user
#        -dict_pre : dict
#            Contains the configuration used to create the preprocessing input 
#            file
#        -dict_solver : dict
#            Contains the configuration used to create the solver input file
#        -dict_post : dict
#            Contains the configuration used to create the postprocessing input
#            file
#        -dict_ref : dict
#            Contains the configuration used to modify the reference input file
#    Outputs:
#        -dict_pre : dict
#        -dict_solver : dict
#        -dict_post : dict
#        -dict_ref : dict
# =============================================================================
#     Part to configure the dict_solver
# =============================================================================
    dict_solver["stream_parameters"]["u_inf"] = user_var["u_inf"] 
    dict_solver["stream_parameters"]["P_inf"] = user_var["P_inf"]
    dict_solver["stream_parameters"]["a_inf"] = user_var["a_inf"]
    dict_solver["stream_parameters"]["mu_inf"] = user_var["mu_inf"]
    dict_solver["stream_parameters"]["rho_inf"] = user_var["rho_inf"]
    
    dict_solver["time_parameters"]["dt"] = str(user_var["dt_timestep"])
    dict_solver["time_parameters"]["tend"] = str(user_var["simulation_time"])
    
    
    dict_solver["execution_parameters"]["basename"] = user_var["results_dir_solver"]
# =============================================================================
#     Part to configure the dict_post
# =============================================================================
    dict_post["Data name information"]["data_basename"] = user_var["results_dir_solver"]+"/sim"
    dict_post["Data name information"]["basename"] = user_var["results_dir_post"]+"/post"
    dict_post["analysis_loads"]["name"] = user_var["loads_dat_file_name"]
    dict_post["analysis_loads"]["end_res"] = str(int(user_var["simulation_time"]/user_var["dt_timestep"])+1)
    
# =============================================================================
#     Part to calculate the axis inclined to use and configure the reference
# =============================================================================
    inclination = user_var["inclination"]
    rot_matrix = R.from_euler('x', inclination, degrees = True)
    rot_matrix = rot_matrix.as_matrix()
    original_axis = np.transpose(np.array([0, 0, 1]))
    inclined_axis = np.matmul(rot_matrix, original_axis)

    dict_ref["rot_axis"] = "(/" + str(inclined_axis.tolist())[1:-1] + "/)"
    dict_ref["rot_rate"] = user_var["rot_rate"]
    dict_ref["n_blades"] = str(user_var["n_blades"])
# =============================================================================  
    return dict_pre, dict_solver, dict_post, dict_ref