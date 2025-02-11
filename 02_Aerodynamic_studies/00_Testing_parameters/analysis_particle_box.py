import numpy as np
from matplotlib import pyplot as plt
from scipy.signal import find_peaks
from scipy.signal import welch, periodogram

def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []

folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/00_Forward_flight/01_Compare_box_particles"

wo_box = folder+"/dust_post_out_wo_box/post_dat_loads_base.dat"
with_box = folder+"/dust_post_out/post_dat_loads_base.dat"

data_wo_box = open(wo_box, 'r')
data_wo_box = data_wo_box.read().splitlines(True)
loads_wo_box = np.zeros((len(data_wo_box[10:-10]), 6))    

data_with_box= open(with_box, 'r')
data_with_box = data_with_box.read().splitlines(True)
loads_with_box = np.zeros((len(data_with_box[10:-10]), 6))    

t0 = list(map(tryFloat, data_wo_box[4].strip().split()))[0]
t1 = list(map(tryFloat, data_wo_box[5].strip().split()))[0]

time_list = np.arange(list(map(tryFloat, data_wo_box[11].strip().split()))[0], list(map(tryFloat, data_wo_box[-10].strip().split()))[0], t1-t0)
fs = 1/(t1-t0)
for index in range(len(data_wo_box[10:-10])):
    line_wo_box = data_wo_box[10+index]
    line_float_wo_box = list(map(tryFloat, line_wo_box.strip().split()))
    loads_wo_box[index, :] = line_float_wo_box[1:7]
    
    line_with_box = data_with_box[10+index]
    line_float_with_box = list(map(tryFloat, line_with_box.strip().split()))
    loads_with_box[index, :] = line_float_with_box[1:7]
    
frequencies, PSD_fx_wo_box = periodogram(loads_wo_box[:, 0], fs, nfft=3000)
frequencies, PSD_fy_wo_box = periodogram(loads_wo_box[:, 1], fs, nfft=3000)
frequencies, PSD_fz_wo_box = periodogram(loads_wo_box[:, 2], fs, nfft=3000)
frequencies, PSD_mx_wo_box = periodogram(loads_wo_box[:, 3], fs, nfft=3000)
frequencies, PSD_my_wo_box = periodogram(loads_wo_box[:, 4], fs, nfft=3000)
frequencies, PSD_mz_wo_box = periodogram(loads_wo_box[:, 5], fs, nfft=3000)

frequencies, PSD_fx_with_box = periodogram(loads_with_box[:, 0], fs, nfft=3000)
frequencies, PSD_fy_with_box = periodogram(loads_with_box[:, 1], fs, nfft=3000)
frequencies, PSD_fz_with_box = periodogram(loads_with_box[:, 2], fs, nfft=3000)
frequencies, PSD_mx_with_box = periodogram(loads_with_box[:, 3], fs, nfft=3000)
frequencies, PSD_my_with_box = periodogram(loads_with_box[:, 4], fs, nfft=3000)
frequencies, PSD_mz_with_box = periodogram(loads_with_box[:, 5], fs, nfft=3000)

time_wo_box = 2450.666
time_with_box = 1746.478
#
#plt.figure(1)
#plt.plot(time_list, loads_wo_box[:,0])
#plt.plot(time_list, loads_with_box[:,0])
#
#plt.figure(2)
#plt.plot(time_list, loads_wo_box[:,1])
#plt.plot(time_list, loads_with_box[:,1])
#plt.figure(3)
#plt.plot(time_list, loads_wo_box[:,2])
#plt.plot(time_list, loads_with_box[:,2])
#    
#plt.figure(4)
#plt.plot(time_list, loads_wo_box[:,3])
#plt.plot(time_list, loads_with_box[:,3])
#plt.figure(5)
#plt.plot(time_list, loads_wo_box[:,4])
#plt.plot(time_list, loads_with_box[:,4])
#plt.figure(6)
#plt.plot(time_list, loads_wo_box[:,5])
#plt.plot(time_list, loads_with_box[:,5])


plt.figure(1+6)
plt.plot(frequencies, PSD_fx_wo_box)
plt.plot(frequencies, PSD_fx_with_box)
plt.vlines(20, 0, max(PSD_fx_wo_box), colors='k',linestyles='dashed')
plt.figure(2+6)
plt.plot(frequencies, PSD_fy_wo_box)
plt.plot(frequencies, PSD_fy_with_box)
plt.vlines(20, 0, max(PSD_fy_wo_box), colors='k',linestyles='dashed')
plt.figure(3+6)
plt.plot(frequencies, PSD_fz_wo_box)
plt.plot(frequencies, PSD_fz_with_box)
plt.vlines(20, 0, max(PSD_fz_wo_box), colors='k',linestyles='dashed')
plt.figure(4+6)
plt.plot(frequencies, PSD_mx_wo_box)
plt.plot(frequencies, PSD_mx_with_box)
plt.vlines(20, 0, max(PSD_mx_wo_box), colors='k',linestyles='dashed')
plt.figure(5+6)
plt.plot(frequencies, PSD_my_wo_box)
plt.plot(frequencies, PSD_my_with_box)
plt.vlines(20, 0, max(PSD_my_wo_box), colors='k',linestyles='dashed')
plt.figure(6+6)
plt.plot(frequencies, PSD_mz_wo_box)
plt.plot(frequencies, PSD_mz_with_box)
plt.vlines(20, 0, max(PSD_mz_wo_box), colors='k',linestyles='dashed')
#index_peak_fx = find_peaks(PSD_fx)[0][0:9]
#peak_fx = PSD_fx[index_peak_fx]
#peak_frequency_fx = frequencies_fx[index_peak_fx]
#
#index_peak_fy = find_peaks(PSD_fy)[0][0:9]
#peak_fy = PSD_fy[index_peak_fy]
#peak_frequency_fy = frequencies_fy[index_peak_fy]
#
#index_peak_fz = find_peaks(PSD_fz)[0][0:9]
#peak_fz = PSD_fz[index_peak_fz]
#peak_frequency_fz = frequencies_fz[index_peak_fz]
#
#index_peak_mx = find_peaks(PSD_mx)[0][0:9]
#peak_mx = PSD_mx[index_peak_mx]
#peak_frequency_mx = frequencies_mx[index_peak_mx]
#
#index_peak_my = find_peaks(PSD_my)[0][0:9]
#peak_my = PSD_my[index_peak_my]
#peak_frequency_my = frequencies_my[index_peak_my]
#
#index_peak_mz = find_peaks(PSD_mz)[0][0:9]
#peak_mz = PSD_mz[index_peak_mz]
#peak_frequency_mz = frequencies_mz[index_peak_mz]
