#import fileinput
#import sys
import re
import subprocess

def interface():
    # interface() function runs the executables of DUST using the subprocess library after the input file creation
    # inputs: none
    # outputs: files with the solver and post-processing executables
  
    dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
    dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
    dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"

    subprocess.run(dust_pre)
    subprocess.run(dust)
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
        
    for opt in dict_config:
        if dict_config[opt] == "":
            continue
        elif "analysis" in opt:
            f.write(f"analysis" + "= { \n")
            analysis_var = dict_config[opt]
            for opt_analysis in analysis_var:
                if analysis_var[opt_analysis] == "":
                    continue
                f.write(f"{opt_analysis} = {analysis_var[opt_analysis]} \n")
            f.write("}"+ "\n")	
        else:
            f.write(f"{opt} = {dict_config[opt]} \n")
            
def write_geom_file(geom_name, dict_config):
    f = open(f"{geom_name}", "w")
    for opt in dict_config:
        if dict_config[opt] == "":
            continue
        else:
            f.write(f"{opt} = {dict_config[opt]} \n")
    pass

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