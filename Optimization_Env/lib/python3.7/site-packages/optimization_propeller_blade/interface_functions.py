#import fileinput
#import sys
import re
import subprocess
import os

def interface(options, pc_id, input_files_folder):
# =============================================================================
#      interface() function runs the executables of DUST using the subprocess library after the input file creation
#      inputs:
#     - options: string
#         Defines which executables should be run
#      outputs: files with the solver and post-processing executables
# =============================================================================
    cur_dir = os.getcwd()
    if cur_dir != input_files_folder:
        os.chdir(input_files_folder)
    if pc_id == "ht505":
        dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
        dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
        dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
    elif pc_id == "htcuda150":
        dust_pre="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust_pre"
        dust="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust"
        dust_post="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust_post"
    elif pc_id == "htcuda180":
        dust_pre="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_pre"
        dust="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust"
        dust_post="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_post"
#    dust_pre = "dust_pre"
#    dust = "dust"
#    dust_post = "dust_post"
    if options == "all":
        subprocess.run(dust_pre)
#        subprocess.run(parallel)
#        subprocess.run(parallel)
        subprocess.run(dust)
        subprocess.run(dust_post)
    elif options == "pre":
        subprocess.run(dust_pre)
    elif options == "solver":
        subprocess.run(dust)
    elif options == "post":
        subprocess.run(dust_post)
    os.chdir(cur_dir)
def write_file_inputs(file_type, dict_config, save_folder):
# This function reads a dictionary containing the configuration parameters of 
# DUST file input (pre, solver, post, geometry, reference)
# input:
# - file_type (string): contains the type of input file (pre, solver, post)
# - dict_config (dictionary): contains as items the parameters of input file
#
# output: dust_pre.in: 
# - file used as input file to run DUST executables correctly
    file_dict = {"pre": "dust_pre", "solver": "dust", "post": "dust_post"}
    f = open(f"{save_folder}/{file_dict[file_type]}.in", "w")
        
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
                elif opt_analysis == "box_sect":
                    box_sect_dict = analysis_var["box_sect"]
                    f.write(f"box_sect" + "= { \n")
                    for opt_box in box_sect_dict:
                        f.write(f"{opt_box} = {box_sect_dict[opt_box]} \n")
                    f.write("}"+ "\n")
                    continue
                elif "variable" in opt_analysis:
                    f.write(f"variable = {analysis_var[opt_analysis]} \n")
                    continue
                f.write(f"{opt_analysis} = {analysis_var[opt_analysis]} \n")
            f.write("}"+ "\n")
            if analysis_var["type"] =="viz":
                f.write(f"! Analysis definitions \n")
                f.write(f"analysis" + "= { \n")
                for opt_analysis in analysis_var:
                    if analysis_var[opt_analysis] == "":
                        continue
                    elif opt_analysis == "wake":
                        f.write(f"{opt_analysis} = F \n")
                    elif opt_analysis == "name":
                        f.write(f"{opt_analysis} = {analysis_var[opt_analysis]}_no_wake \n")
                    elif "variable" in opt_analysis:
                        f.write(f"variable = {analysis_var[opt_analysis]} \n")
                        continue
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
            
def write_geom_file(geom_name, dict_config, save_folder):
    f = open(f"{save_folder}/{geom_name}", "w")
    for head_sec in dict_config:
        f.write(f"! {head_sec} \n")
        for opt in dict_config[head_sec]:
            current_sec = dict_config[head_sec]
            if current_sec[opt] == "":
                continue
            f.write(f"{opt} = {current_sec[opt]} \n")

def modify_reference(name_file, dict_config, save_folder):
# This function reads and rewrite the reference input file with modified params   
# input:
# - name_file (string): reference input file name 
# - dict_config (dictionary): dictionary containing the parameter names and the
# new value for these parameters    
# output:
# - rewritten file with new parameter values
    file = open(f"./{name_file}.in", "r")
    fileread = file.read()
    for opt in dict_config:
        fileread = re.sub(opt+" = .*", f"{opt} = {dict_config[opt]}", fileread)
    file = open(f"{save_folder}/{name_file}.in", "w")       
    file.write(fileread)
    