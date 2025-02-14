import os
import numpy as np
from matplotlib import pyplot as plt
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
path_results = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/00_Forward_flight/01_Compare_box_particles/"
folder_post = "dust_post_out"
file_name = "post_dat_loads_base_"
file_extension = ".dat"

def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []
    
for num_results in range(2, 9):
    num_elem = 4-(num_results-1)*0.25
    path_file = os.path.join(path_results, folder_post+str(num_results),
                             file_name+str(num_results)+file_extension)
    start_index = 15
    data = open(path_file, 'r')
    
    data = data.read().splitlines(True)
    t0 = list(map(tryFloat, data[4].strip().split()))[0]
    t1 = list(map(tryFloat, data[5].strip().split()))[0]
    
    time_list = np.arange(list(map(tryFloat, data[start_index].strip().split()))[0], list(map(tryFloat, data[-2].strip().split()))[0], t1-t0)
    fs = 1/(t1-t0)
    loads = np.zeros((len(data[start_index:-2]), 6))
    
    for index, line in enumerate(data[start_index:-2]):
        line_float = list(map(tryFloat, line.strip().split()))
        loads[index, :] = line_float[1:7]
        
    plt.figure(7)
    plt.plot(time_list, loads[:,0], label=f"F_x num_elem_radial={num_elem}")
    plt.legend()
    plt.figure(8)
    plt.plot(time_list, loads[:,1], label=f"F_y num_elem_radial={num_elem}")
    plt.legend()
    plt.figure(9)
    plt.plot(time_list, loads[:,2], label=f"F_z num_elem_radial={num_elem}")
    plt.legend()
    plt.figure(10)
    plt.plot(time_list, loads[:,3], label=f"M_x num_elem_radial={num_elem}")
    plt.legend()
    plt.figure(11)
    plt.plot(time_list, loads[:,4], label=f"M_y num_elem_radial={num_elem}")
    plt.legend()
    plt.figure(12)
    plt.plot(time_list, loads[:,5], label=f"M_z num_elem_radial={num_elem}")
    plt.legend()