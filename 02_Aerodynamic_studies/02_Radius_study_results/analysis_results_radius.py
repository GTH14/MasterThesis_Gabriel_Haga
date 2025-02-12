import os
import numpy as np
from matplotlib import pyplot as plt
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
path_results = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/Radius_results/"
folder_post = "dust_post_out"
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
for num_results in range(3, 8):
    num_elem = 10+(num_results-1)*5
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
    
#    if num_results > 1:
#        rms_fx.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,0]-old_loads[:,0])**2)))
#        rms_fy.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,1]-old_loads[:,1])**2)))
#        rms_fz.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,2]-old_loads[:,2])**2)))
#        rms_mx.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,3]-old_loads[:,3])**2)))
#        rms_my.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,4]-old_loads[:,4])**2)))
#        rms_mz.append(np.sqrt(1/len(loads[:,0])*np.sum((loads[:,5]-old_loads[:,5])**2)))
        
    frequencies, PSD_fx = periodogram(loads[:, 0], fs)
    frequencies, PSD_fy = periodogram(loads[:, 1], fs)
    frequencies, PSD_fz = periodogram(loads[:, 2], fs)
    frequencies, PSD_mx = periodogram(loads[:, 3], fs)
    frequencies, PSD_my = periodogram(loads[:, 4], fs)
    frequencies, PSD_mz = periodogram(loads[:, 5], fs)
    
    frequencies1, PSD_fx1 = periodogram(np.concatenate((np.flip(loads[:, 0]), loads[:, 0])), fs)
    frequencies1, PSD_fy1 = periodogram(np.concatenate((np.flip(loads[:, 1]), loads[:, 1])), fs)
    frequencies1, PSD_fz1 = periodogram(np.concatenate((np.flip(loads[:, 2]), loads[:, 2])), fs)
    frequencies1, PSD_mx1 = periodogram(np.concatenate((np.flip(loads[:, 3]), loads[:, 3])), fs)
    frequencies1, PSD_my1 = periodogram(np.concatenate((np.flip(loads[:, 4]), loads[:, 4])), fs)
    frequencies1, PSD_mz1 = periodogram(np.concatenate((np.flip(loads[:, 5]), loads[:, 5])), fs)
    
    frequencies2, PSD_fx2 = periodogram(loads[:, 0]-np.linspace(loads[0,0], loads[-1,0], len(loads[:,0])), fs)
    frequencies2, PSD_fy2 = periodogram(loads[:, 1]-np.linspace(loads[0,1], loads[-1,1], len(loads[:,0])), fs)
    frequencies2, PSD_fz2 = periodogram(loads[:, 2]-np.linspace(loads[0,2], loads[-1,2], len(loads[:,0])), fs)
    frequencies2, PSD_mx2 = periodogram(loads[:, 3]-np.linspace(loads[0,3], loads[-1,3], len(loads[:,0])), fs)
    frequencies2, PSD_my2 = periodogram(loads[:, 4]-np.linspace(loads[0,4], loads[-1,4], len(loads[:,0])), fs)
    frequencies2, PSD_mz2 = periodogram(loads[:, 5]-np.linspace(loads[0,5], loads[-1,5], len(loads[:,0])), fs)
#    if num_results == 1:
#    plt.figure(1)
##        plt.plot(frequencies1, PSD_fx1, label=f"F_x num_elem_radial={num_elem}")
#    plt.plot(frequencies, PSD_fx, label=f"F_x num_elem_radial={num_elem}")
##        plt.plot(frequencies2, PSD_fx2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(2)
##        plt.plot(frequencies1, PSD_fy1, label=f"F_y num_elem_radial={num_elem}")
#    plt.plot(frequencies, PSD_fy, label=f"F_y num_elem_radial={num_elem}")
##        plt.plot(frequencies2, PSD_fy2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(3)
##        plt.plot(frequencies1, PSD_fz1, label=f"F_z num_elem_radial={num_elem}")
#    plt.plot(frequencies, PSD_fz, label=f"F_z num_elem_radial={num_elem}")
##        plt.plot(frequencies2, PSD_fz2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(4)
##        plt.plot(frequencies1, PSD_mx1, label=f"M_x num_elem_radial={num_elem}")
#    plt.plot(frequencies, PSD_mx, label=f"M_x num_elem_radial={num_elem}")
##        plt.plot(frequencies2, PSD_mx2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(5)
##        plt.plot(frequencies1, PSD_my1, label=f"M_y num_elem_radial={num_elem}")
#    plt.plot(frequencies, PSD_my, label=f"M_y num_elem_radial={num_elem}")
##        plt.plot(frequencies2, PSD_my2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(6)
##        plt.plot(frequencies1, PSD_mz1, label=f"M_z num_elem_radial={num_elem}")
#    plt.plot(frequencies, PSD_mz, label=f"M_z num_elem_radial={num_elem}")
##        plt.plot(frequencies2, PSD_mz2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    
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
    
    old_loads = loads
#    pass
