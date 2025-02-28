import os
import numpy as np
from matplotlib import pyplot as plt
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
path_results = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/02_Box_particle/02_Trial_x"
folder_post = "dust_post_out_"
file_name = "post_dat_loads_base_"
file_extension = ".dat"

def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []

rms_fx = []
rms_fy = []
rms_fz = []

rms_mx = []
rms_my = []
rms_mz = []

old_loads = []
old_time_list = []

type_loads = ["F_x", "F_y", "F_z", "M_x", "M_y", "M_z"]
for num_results in range(1, 7):
    num_elem = 5-(num_results-1)*0.5
    path_file = os.path.join(path_results, folder_post+str(num_results),
                             file_name+str(num_results)+file_extension)
    start_index = 10
    end_index = 10
    data = open(path_file, 'r')
    
    last_index = 72
    data = data.read().splitlines(True)
    t0 = list(map(tryFloat, data[4].strip().split()))[0]
    t1 = list(map(tryFloat, data[5].strip().split()))[0]
    

#    time_list = np.linspace(0, list(map(tryFloat, data[-2].strip().split()))[0], len(data[start_index:-2]))
    fs = 1/(t1-t0)
    loads = np.zeros((len(data[start_index:-end_index]), 6))
    time_list = np.zeros((len(data[start_index:-end_index]), 1))
    for index, line in enumerate(data[start_index:-end_index]):
        line_float = list(map(tryFloat, line.strip().split()))
        time_list[index] = line_float[0]
        loads[index, :] = line_float[1:7]
        
#    if len(old_loads) != 0:
#        diff = loads[-last_index:]-old_loads[-last_index:]
#        
#        for index, type_load in enumerate(type_loads):
#            plt.figure(10+index)
#            plt.plot(diff[:,index]/np.mean(loads[:, index]), label=f"{type_load} old_num_rotations={num_elem-1}")
#            plt.legend()
#
        
#    if num_results > 1:
#        rms_fx.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,0]-old_loads[:,0])**2)))
#        rms_fy.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,1]-old_loads[:,1])**2)))
#        rms_fz.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,2]-old_loads[:,2])**2)))
#        rms_mx.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,3]-old_loads[:,3])**2)))
#        rms_my.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,4]-old_loads[:,4])**2)))
#        rms_mz.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,5]-old_loads[:,5])**2)))
        
        
##    
    for index, type_load in enumerate(type_loads):
        plt.figure(7+index)
        plt.plot(time_list, loads[:,index], label=f"{type_load} box_length={num_elem}")
        plt.legend()

    
    old_loads = loads
    old_time_list = time_list
#    pass
