import os
import numpy as np
from matplotlib import pyplot as plt
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
path_results = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/02_Convergence_studies/Chord_results_final/"
folder_post = "dust_post_out"
file_name = "post_dat_loads_base_"
file_extension = ".dat"

def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []

#rms_fx = []
#rms_fy = []
#rms_fz = []
#
#rms_mx = []
#rms_my = []
#rms_mz = []

index_cut = 10

old_loads = []
for num_results in range(5, 12):
    num_elem = 10+(num_results-1)*5
    path_file = os.path.join(path_results, folder_post+str(num_results),
                             file_name+str(num_results)+file_extension)
    start_index = 15
    data = open(path_file, 'r')
    
    data = data.read().splitlines(True)
    t0 = list(map(tryFloat, data[4].strip().split()))[0]
    t1 = list(map(tryFloat, data[5].strip().split()))[0]
    
    time_list = np.arange(list(map(tryFloat, data[start_index+1].strip().split()))[0], list(map(tryFloat, data[-start_index].strip().split()))[0], t1-t0)
    fs = 1/(t1-t0)
    loads = np.zeros((len(data[start_index:-start_index]), 6))
    
    for index, line in enumerate(data[start_index:-start_index]):
        line_float = list(map(tryFloat, line.strip().split()))
        loads[index, :] = line_float[1:7]
#    
#    if num_results > 2:
#        rms_fx.append(np.sqrt(1/len(loads[:,0])*np.sum(((loads[:,0]-old_loads[:,0]))**2)))
#        rms_fy.append(np.sqrt(1/len(loads[:,1])*np.sum(((loads[:,1]-old_loads[:,1]))**2)))
#        rms_fz.append(np.sqrt(1/len(loads[:,2])*np.sum(((loads[:,2]-old_loads[:,2]))**2)))
#        rms_mx.append(np.sqrt(1/len(loads[:,3])*np.sum(((loads[:,3]-old_loads[:,3]))**2)))
#        rms_my.append(np.sqrt(1/len(loads[:,4])*np.sum(((loads[:,4]-old_loads[:,4]))**2)))
#        rms_mz.append(np.sqrt(1/len(loads[:,5])*np.sum(((loads[:,5]-old_loads[:,5]))**2)))
        
        
        
#    fft_fx = 2*np.abs(fft((loads[:, 0]-np.mean(loads[:, 0]))/len(loads[:,0])))
#    fft_fy = 2*np.abs(fft((loads[:, 1]-np.mean(loads[:, 1]))/len(loads[:,0])))
#    fft_fz = 2*np.abs(fft((loads[:, 2]-np.mean(loads[:, 2]))/len(loads[:,0])))
#    fft_mx = 2*np.abs(fft((loads[:, 3]-np.mean(loads[:, 3]))/len(loads[:,0])))
#    fft_my = 2*np.abs(fft((loads[:, 4]-np.mean(loads[:, 4]))/len(loads[:,0])))
#    fft_mz = 2*np.abs(fft((loads[:, 5]-np.mean(loads[:, 5]))/len(loads[:,0])))
#    
#    freq_fft = fftfreq(fft_fx.size, d=t1-t0)
#    
#    index_peak_fx = find_peaks(fft_fx)[0]
#    index_peak_fy = find_peaks(fft_fy)[0]
#    index_peak_fz = find_peaks(fft_fz)[0]
#    index_peak_mx = find_peaks(fft_mx)[0]
#    index_peak_my = find_peaks(fft_my)[0]
#    index_peak_mz = find_peaks(fft_mz)[0]
#    
#    
#    peak_fx = fft_fx[index_peak_fx]
#    peak_fy = fft_fy[index_peak_fy]
#    peak_fz = fft_fz[index_peak_fz]
#    peak_mx = fft_mx[index_peak_mx]
#    peak_my = fft_my[index_peak_my]
#    peak_mz = fft_mz[index_peak_mz]
#    
#    freq_peak_fx = freq_fft[index_peak_fx]
#    freq_peak_fy = freq_fft[index_peak_fy]
#    freq_peak_fz = freq_fft[index_peak_fz]
#    freq_peak_mx = freq_fft[index_peak_mx]
#    freq_peak_my = freq_fft[index_peak_my]
#    freq_peak_mz = freq_fft[index_peak_mz]
#    harmonic_freq = 20
#    freq_harmonic_fx = freq_peak_fx[np.argwhere(np.abs(freq_peak_fx-harmonic_freq)==np.min(np.abs(freq_peak_fx-harmonic_freq)))]
#    freq_harmonic_fy = freq_peak_fy[np.argwhere(np.abs(freq_peak_fy-harmonic_freq)==np.min(np.abs(freq_peak_fy-harmonic_freq)))]
#    freq_harmonic_fz = freq_peak_fz[np.argwhere(np.abs(freq_peak_fz-harmonic_freq)==np.min(np.abs(freq_peak_fz-harmonic_freq)))]
#    freq_harmonic_mx = freq_peak_mx[np.argwhere(np.abs(freq_peak_mx-harmonic_freq)==np.min(np.abs(freq_peak_mx-harmonic_freq)))]
#    freq_harmonic_my = freq_peak_my[np.argwhere(np.abs(freq_peak_my-harmonic_freq)==np.min(np.abs(freq_peak_my-harmonic_freq)))]
#    freq_harmonic_mz = freq_peak_mz[np.argwhere(np.abs(freq_peak_mz-harmonic_freq)==np.min(np.abs(freq_peak_mz-harmonic_freq)))]
#    
#    n_harmonic_value_fx = peak_fx[np.argwhere(np.abs(freq_peak_fx-harmonic_freq)==np.min(np.abs(freq_peak_fx-harmonic_freq)))]
#    n_harmonic_value_fy = peak_fy[np.argwhere(np.abs(freq_peak_fy-harmonic_freq)==np.min(np.abs(freq_peak_fy-harmonic_freq)))]
#    n_harmonic_value_fz = peak_fz[np.argwhere(np.abs(freq_peak_fz-harmonic_freq)==np.min(np.abs(freq_peak_fz-harmonic_freq)))]
#    n_harmonic_value_mx = peak_mx[np.argwhere(np.abs(freq_peak_mx-harmonic_freq)==np.min(np.abs(freq_peak_mx-harmonic_freq)))]
#    n_harmonic_value_my = peak_my[np.argwhere(np.abs(freq_peak_my-harmonic_freq)==np.min(np.abs(freq_peak_my-harmonic_freq)))]
#    n_harmonic_value_mz = peak_mz[np.argwhere(np.abs(freq_peak_mz-harmonic_freq)==np.min(np.abs(freq_peak_mz-harmonic_freq)))]
#    frequencies, PSD_fx = periodogram(loads[:, 0], fs)
#    frequencies, PSD_fy = periodogram(loads[:, 1], fs)
#    frequencies, PSD_fz = periodogram(loads[:, 2], fs)
#    frequencies, PSD_mx = periodogram(loads[:, 3], fs)
#    frequencies, PSD_my = periodogram(loads[:, 4], fs)
#    frequencies, PSD_mz = periodogram(loads[:, 5], fs)
#    
#    frequencies1, PSD_fx1 = periodogram(np.concatenate((np.flip(loads[:, 0]), loads[:, 0])), fs)
#    frequencies1, PSD_fy1 = periodogram(np.concatenate((np.flip(loads[:, 1]), loads[:, 1])), fs)
#    frequencies1, PSD_fz1 = periodogram(np.concatenate((np.flip(loads[:, 2]), loads[:, 2])), fs)
#    frequencies1, PSD_mx1 = periodogram(np.concatenate((np.flip(loads[:, 3]), loads[:, 3])), fs)
#    frequencies1, PSD_my1 = periodogram(np.concatenate((np.flip(loads[:, 4]), loads[:, 4])), fs)
#    frequencies1, PSD_mz1 = periodogram(np.concatenate((np.flip(loads[:, 5]), loads[:, 5])), fs)
#    
#    frequencies2, PSD_fx2 = periodogram(loads[:, 0]-np.linspace(loads[0,0], loads[-1,0], len(loads[:,0])), fs)
#    frequencies2, PSD_fy2 = periodogram(loads[:, 1]-np.linspace(loads[0,1], loads[-1,1], len(loads[:,0])), fs)
#    frequencies2, PSD_fz2 = periodogram(loads[:, 2]-np.linspace(loads[0,2], loads[-1,2], len(loads[:,0])), fs)
#    frequencies2, PSD_mx2 = periodogram(loads[:, 3]-np.linspace(loads[0,3], loads[-1,3], len(loads[:,0])), fs)
#    frequencies2, PSD_my2 = periodogram(loads[:, 4]-np.linspace(loads[0,4], loads[-1,4], len(loads[:,0])), fs)
#    frequencies2, PSD_mz2 = periodogram(loads[:, 5]-np.linspace(loads[0,5], loads[-1,5], len(loads[:,0])), fs)
#    if num_results == 1:
#    plt.figure(1)
#    plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_fx[:int((fft_fx.size+1)/2)], label=f"F_x num_elem_radial={num_elem}")
##    plt.plot(frequencies1, PSD_fx1, label=f"F_x num_elem_radial={num_elem}")
##    plt.plot(frequencies, PSD_fx, label=f"F_x num_elem_radial={num_elem}")
##    plt.plot(frequencies2, PSD_fx2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(2)
#    plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_fy[:int((fft_fx.size+1)/2)], label=f"F_y num_elem_radial={num_elem}")
##    plt.plot(frequencies1, PSD_fy1, label=f"F_y num_elem_radial={num_elem}")
##    plt.plot(frequencies, PSD_fy, label=f"F_y num_elem_radial={num_elem}")
##    plt.plot(frequencies2, PSD_fy2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(3)
#    plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_fy[:int((fft_fx.size+1)/2)], label=f"F_z num_elem_radial={num_elem}")
##    plt.plot(frequencies1, PSD_fz1, label=f"F_z num_elem_radial={num_elem}")
##    plt.plot(frequencies, PSD_fz, label=f"F_z num_elem_radial={num_elem}")
##    plt.plot(frequencies2, PSD_fz2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(4)
#    plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_mx[:int((fft_fx.size+1)/2)], label=f"M_x num_elem_radial={num_elem}")
##    plt.plot(frequencies1, PSD_mx1, label=f"M_x num_elem_radial={num_elem}")
##    plt.plot(frequencies, PSD_mx, label=f"M_x num_elem_radial={num_elem}")
##    plt.plot(frequencies2, PSD_mx2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(5)
#    plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_my[:int((fft_fx.size+1)/2)], label=f"M_y num_elem_radial={num_elem}")
##    plt.plot(frequencies1, PSD_my1, label=f"M_y num_elem_radial={num_elem}")
##    plt.plot(frequencies, PSD_my, label=f"M_y num_elem_radial={num_elem}")
##    plt.plot(frequencies2, PSD_my2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
#    plt.figure(6)
#    plt.plot(freq_fft[:int((fft_fx.size+1)/2)], fft_mz[:int((fft_fx.size+1)/2)], label=f"M_z num_elem_radial={num_elem}")
##    plt.plot(frequencies1, PSD_mz1, label=f"M_z num_elem_radial={num_elem}")
##    plt.plot(frequencies, PSD_mz, label=f"M_z num_elem_radial={num_elem}")
##    plt.plot(frequencies2, PSD_mz2, label=f"F_x num_elem_radial={num_elem}")
#    plt.legend()
###    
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

#index_converge_fx = np.argwhere(np.array(rms_fx)<1)
#index_converge_fy = np.argwhere(np.array(rms_fy)<1e-3)
#index_converge_fz = np.argwhere(np.array(rms_fz)<1e-3)
#index_converge_mx = np.argwhere(np.array(rms_mx)<1e-3)
#index_converge_my = np.argwhere(np.array(rms_my)<1e-3)
#index_converge_mz = np.argwhere(np.array(rms_mz)<1e-3)

