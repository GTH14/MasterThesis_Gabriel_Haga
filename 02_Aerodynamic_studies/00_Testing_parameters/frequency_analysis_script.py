import os
import numpy as np
from matplotlib import pyplot as plt
from scipy.signal import find_peaks
from scipy.signal import welch
#from mpl_toolkits.mplot3d import axes3d
run_dir = '/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/00_Testing_parameters'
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
modify_reference("./reference", dict_reference)
write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
write_file_inputs("pre", dict_pre)

results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/00_Forward_flight"
# =============================================================================
# Runs the loop to get the results for the convergence study first it is for 
# the chord elements
# =============================================================================
#while counter < 3:
# Redefine the number of points chordwise
# Recalculate the mesh and save the dat files which define it
mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"])

solver_folder = results_folder+"/dust_out"
if not(os.path.isdir(solver_folder)):
    os.mkdir(solver_folder)
dict_solver["execution_parameters"]["basename"] = solver_folder+"/sim"
write_file_inputs("solver", dict_solver)

post_folder = results_folder+"/dust_post_out"
if not(os.path.isdir(post_folder)):
    os.mkdir(post_folder)

dict_post["Data name information"]["data_basename"] = solver_folder+"/sim"
dict_post["Data name information"]["basename"] = post_folder+"/post"
dict_post["analysis"]["name"] = "visual_pressure_mesh"
dict_post["analysis1"]["name"] = "dat_loads_base"
write_file_inputs("post", dict_post)
interface(options = "all", pc_id="ht505") 

post_file = post_folder+"/post"+"_"+dict_post["analysis1"]["name"]+".dat"

timesteps = int(dict_post["analysis"]["end_res"])
force_matrix = np.zeros((timesteps,3))
moment_matrix = np.zeros((timesteps,3))
data = open(post_file, 'r')
data = data.read().splitlines(True)
loads = np.zeros((len(data[50:-50]), 6))    
t0 = list(map(tryFloat, data[4].strip().split()))[0]
t1 = list(map(tryFloat, data[5].strip().split()))[0]

time_list = np.arange(list(map(tryFloat, data[50].strip().split()))[0], list(map(tryFloat, data[-50].strip().split()))[0], t1-t0)
fs = 1/(t1-t0)
for index, line in enumerate(data[50:-50]):
    line_float = list(map(tryFloat, line.strip().split()))
    loads[index, :] = line_float[1:7]
    
frequencies_fx, PSD_fx = welch(loads[:, 0], fs)
frequencies_fy, PSD_fy = welch(loads[:, 1], fs)
frequencies_fz, PSD_fz = welch(loads[:, 2], fs)
frequencies_mx, PSD_mx = welch(loads[:, 3], fs)
frequencies_my, PSD_my = welch(loads[:, 4], fs)
frequencies_mz, PSD_mz = welch(loads[:, 5], fs)

index_peak_fx = find_peaks(PSD_fx)[0][0:9]
peak_fx = PSD_fx[index_peak_fx]
peak_frequency_fx = frequencies_fx[index_peak_fx]

index_peak_fy = find_peaks(PSD_fy)[0][0:9]
peak_fy = PSD_fy[index_peak_fy]
peak_frequency_fy = frequencies_fy[index_peak_fy]

index_peak_fz = find_peaks(PSD_fz)[0][0:9]
peak_fz = PSD_fz[index_peak_fz]
peak_frequency_fz = frequencies_fz[index_peak_fz]

index_peak_mx = find_peaks(PSD_mx)[0][0:9]
peak_mx = PSD_mx[index_peak_mx]
peak_frequency_mx = frequencies_mx[index_peak_mx]

index_peak_my = find_peaks(PSD_my)[0][0:9]
peak_my = PSD_my[index_peak_my]
peak_frequency_my = frequencies_my[index_peak_my]

index_peak_mz = find_peaks(PSD_mz)[0][0:9]
peak_mz = PSD_mz[index_peak_mz]
peak_frequency_mz = frequencies_mz[index_peak_mz]
