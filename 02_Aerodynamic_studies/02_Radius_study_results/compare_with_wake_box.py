import os
import numpy as np
from matplotlib import pyplot as plt
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
path_results_std = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/Radius_results/"
path_results_box = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/Radius_results_ht180_wo_box/"
folder_post_std = "dust_post_out8"
folder_post_box = "dust_post_out1"
file_name_std = "post_dat_loads_base_8"
file_name_box = "post_dat_loads_base_1"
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

path_file_std = os.path.join(path_results_std, folder_post_std,file_name_std+file_extension)
path_file_box = os.path.join(path_results_box, folder_post_box,file_name_box+file_extension)
start_index = 15
data_std = open(path_file_std, 'r')
data_std = data_std.read().splitlines(True)

data_box = open(path_file_box, 'r')
data_box = data_box.read().splitlines(True)


t0 = list(map(tryFloat, data_std[4].strip().split()))[0]
t1 = list(map(tryFloat, data_std[5].strip().split()))[0]

time_list = np.arange(list(map(tryFloat, data_std[start_index].strip().split()))[0], list(map(tryFloat, data_std[-363].strip().split()))[0], t1-t0)
fs = 1/(t1-t0)
loads_std = np.zeros((len(data_std[start_index:-362]), 6))
loads_box = np.zeros((len(data_box[start_index:-2]), 6))

for index in range(len(data_std[start_index:-362])):
    line_std = data_std[start_index+index]
    line_float_std = list(map(tryFloat, line_std.strip().split()))
    loads_std[index, :] = line_float_std[1:7]
    
    line_box = data_box[start_index+index]
    line_float_box = list(map(tryFloat, line_box.strip().split()))
    loads_box[index, :] = line_float_box[1:7]
    
fft_fx = 2*np.abs(fft((loads_std[:, 0]-np.mean(loads_std[:, 0]))/len(loads_std[:,0])))
fft_fy = 2*np.abs(fft((loads_std[:, 1]-np.mean(loads_std[:, 1]))/len(loads_std[:,0])))
fft_fz = 2*np.abs(fft((loads_std[:, 2]-np.mean(loads_std[:, 2]))/len(loads_std[:,0])))
fft_mx = 2*np.abs(fft((loads_std[:, 3]-np.mean(loads_std[:, 3]))/len(loads_std[:,0])))
fft_my = 2*np.abs(fft((loads_std[:, 4]-np.mean(loads_std[:, 4]))/len(loads_std[:,0])))
fft_mz = 2*np.abs(fft((loads_std[:, 5]-np.mean(loads_std[:, 5]))/len(loads_std[:,0])))

freq_fft = fftfreq(fft_fx.size, d=t1-t0)

index_peak_fx = find_peaks(fft_fx)[0]
index_peak_fy = find_peaks(fft_fy)[0]
index_peak_fz = find_peaks(fft_fz)[0]
index_peak_mx = find_peaks(fft_mx)[0]
index_peak_my = find_peaks(fft_my)[0]
index_peak_mz = find_peaks(fft_mz)[0]


peak_fx = fft_fx[index_peak_fx]
peak_fy = fft_fy[index_peak_fy]
peak_fz = fft_fz[index_peak_fz]
peak_mx = fft_mx[index_peak_mx]
peak_my = fft_my[index_peak_my]
peak_mz = fft_mz[index_peak_mz]

freq_peak_fx = freq_fft[index_peak_fx]
freq_peak_fy = freq_fft[index_peak_fy]
freq_peak_fz = freq_fft[index_peak_fz]
freq_peak_mx = freq_fft[index_peak_mx]
freq_peak_my = freq_fft[index_peak_my]
freq_peak_mz = freq_fft[index_peak_mz]
harmonic_freq = 20
freq_harmonic_fx = freq_peak_fx[np.argwhere(np.abs(freq_peak_fx-harmonic_freq)==np.min(np.abs(freq_peak_fx-harmonic_freq)))]
freq_harmonic_fy = freq_peak_fy[np.argwhere(np.abs(freq_peak_fy-harmonic_freq)==np.min(np.abs(freq_peak_fy-harmonic_freq)))]
freq_harmonic_fz = freq_peak_fz[np.argwhere(np.abs(freq_peak_fz-harmonic_freq)==np.min(np.abs(freq_peak_fz-harmonic_freq)))]
freq_harmonic_mx = freq_peak_mx[np.argwhere(np.abs(freq_peak_mx-harmonic_freq)==np.min(np.abs(freq_peak_mx-harmonic_freq)))]
freq_harmonic_my = freq_peak_my[np.argwhere(np.abs(freq_peak_my-harmonic_freq)==np.min(np.abs(freq_peak_my-harmonic_freq)))]
freq_harmonic_mz = freq_peak_mz[np.argwhere(np.abs(freq_peak_mz-harmonic_freq)==np.min(np.abs(freq_peak_mz-harmonic_freq)))]

n_harmonic_value_fx = peak_fx[np.argwhere(np.abs(freq_peak_fx-harmonic_freq)==np.min(np.abs(freq_peak_fx-harmonic_freq)))]
n_harmonic_value_fy = peak_fy[np.argwhere(np.abs(freq_peak_fy-harmonic_freq)==np.min(np.abs(freq_peak_fy-harmonic_freq)))]
n_harmonic_value_fz = peak_fz[np.argwhere(np.abs(freq_peak_fz-harmonic_freq)==np.min(np.abs(freq_peak_fz-harmonic_freq)))]
n_harmonic_value_mx = peak_mx[np.argwhere(np.abs(freq_peak_mx-harmonic_freq)==np.min(np.abs(freq_peak_mx-harmonic_freq)))]
n_harmonic_value_my = peak_my[np.argwhere(np.abs(freq_peak_my-harmonic_freq)==np.min(np.abs(freq_peak_my-harmonic_freq)))]
n_harmonic_value_mz = peak_mz[np.argwhere(np.abs(freq_peak_mz-harmonic_freq)==np.min(np.abs(freq_peak_mz-harmonic_freq)))]
#
#plt.figure(1)
#plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_fx[:int((fft_fx.size+1)/2)], label=f"F_x num_elem_radial={num_elem}")
#plt.legend()
#
#plt.figure(2)
#plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_fy[:int((fft_fx.size+1)/2)], label=f"F_y num_elem_radial={num_elem}")
#plt.legend()
#
#plt.figure(3)
#plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_fy[:int((fft_fx.size+1)/2)], label=f"F_z num_elem_radial={num_elem}")
#plt.legend()
#
#plt.figure(4)
#plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_mx[:int((fft_fx.size+1)/2)], label=f"M_x num_elem_radial={num_elem}")
#plt.legend()
#
#plt.figure(5)
#plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_my[:int((fft_fx.size+1)/2)], label=f"M_y num_elem_radial={num_elem}")
#plt.legend()
#
#plt.figure(6)
#plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_mz[:int((fft_fx.size+1)/2)], label=f"M_z num_elem_radial={num_elem}")
#plt.legend()
   
plt.figure(7)
plt.plot(time_list, loads_std[:,0], label="F_x standard results")
plt.plot(time_list, loads_box[:,0], label="F_x box results")
plt.legend()
plt.figure(8)
plt.plot(time_list, loads_std[:,1], label="F_y standard results")
plt.plot(time_list, loads_box[:,1], label="F_y box results")
plt.legend()
plt.figure(9)
plt.plot(time_list, loads_std[:,2], label="F_z standard results")
plt.plot(time_list, loads_box[:,2], label="F_z box results")
plt.legend()
plt.figure(10)
plt.plot(time_list, loads_std[:,3], label="M_x standard results")
plt.plot(time_list, loads_box[:,3], label="M_x box results")
plt.legend()
plt.figure(11)
plt.plot(time_list, loads_std[:,4], label="M_y standard results")
plt.plot(time_list, loads_box[:,4], label="M_y box results")
plt.legend()
plt.figure(12)
plt.plot(time_list, loads_std[:,5], label="M_z standard results")
plt.plot(time_list, loads_box[:,5], label="M_z box results}")
plt.legend()

