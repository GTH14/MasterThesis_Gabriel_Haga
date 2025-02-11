import numpy as np
from scipy.signal import find_peaks
from scipy.signal import welch as periodogram
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
def tryFloat(text):
    """Returns only the float(text) and remove the char elements."""
    try:
        return float(text)
    except:
        return []
    
## =============================================================================
##     Aeroacoustic outputs test
## =============================================================================
#file_path = "/home/HT/ge92sos/Results/Test/dust_post_out/post_dat_acoustic-"
#average_SPL = np.zeros((101,1))
#counter = 0
#for timestep in range(1, 102):
#    data = open(file_path+str(timestep)+".dat", "r")
#    data = data.read().splitlines(True)
#    ambient_pressure = list(map(tryFloat, data[2].strip().split()))
#    ambient_pressure = ambient_pressure[2]
#    area_list = np.zeros((len(data[4:]),1))
#    acoustic_pressure_list = np.zeros((len(data[4:]),1))
#    positions_list = np.zeros((len(data[4:]), 3))
##    SPL_list = np.zeros((len(data[4:]),1))
#    pressure0 = 20e-6
#    for index, line in enumerate(data[4:]):
#        line_float = list(map(tryFloat, line.strip().split()))
#        
##        acoustic_pressure = line_float[8] - ambient_pressure
#        acoustic_pressure_list[index] = np.abs(line_float[8] - ambient_pressure)
#        area_list[index] = line_float[6]
#        positions_list[index,:] = line_float[:3]
##        if acoustic_pressure != 0:
##            SPL_list[index] = 20*np.log10(np.abs(acoustic_pressure/pressure0))
##        else:
##            SPL_list[index] = 0
##    if timestep<5:
##        ax = plt.figure(timestep).add_subplot(projection='3d')
##        ax.scatter(positions_list[:,0], positions_list[:,1], positions_list[:,2])
#    average_SPL[counter] = 20*np.log10(np.matmul(np.transpose(area_list), 
#               acoustic_pressure_list)/np.sum(area_list)/pressure0)
##    average_SPL[counter] = np.mean(SPL_list)
#    counter += 1
#    
# =============================================================================
#  Vibration analysis development
# =============================================================================
file_path = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/Chord_results/dust_post_out6/post_dat_loads_base_6.dat"
data = open(file_path, 'r')
data = data.read().splitlines(True)
loads = np.zeros((len(data[50:-50]), 6))    
t0 = list(map(tryFloat, data[4].strip().split()))[0]
t1 = list(map(tryFloat, data[5].strip().split()))[0]

time_list = np.arange(list(map(tryFloat, data[50].strip().split()))[0], list(map(tryFloat, data[-50].strip().split()))[0], t1-t0)
fs = 1/(t1-t0)
for index, line in enumerate(data[50:-50]):
    line_float = list(map(tryFloat, line.strip().split()))
    loads[index, :] = line_float[1:7]

frequencies_fx, PSD_fx = periodogram(loads[:, 0] - np.linspace(loads[0, 0], 
                                     loads[-1, 0], len(loads[:, 0])), fs, nfft = 2000)
frequencies_fy, PSD_fy = periodogram(loads[:, 1] - np.linspace(loads[0, 1], 
                                     loads[-1, 1], len(loads[:, 1])) , fs, nfft = 2000)
frequencies_fz, PSD_fz = periodogram(loads[:, 2] - np.linspace(loads[0, 2], 
                                     loads[-1, 2], len(loads[:, 0])), fs, nfft = 2000)
frequencies_mx, PSD_mx = periodogram(loads[:, 3] - np.linspace(loads[0, 3],
                                     loads[-1, 3], len(loads[:, 0])), fs, nfft = 2000)
frequencies_my, PSD_my = periodogram(loads[:, 4] - np.linspace(loads[0, 4], 
                                     loads[-1, 4], len(loads[:, 4])), fs, nfft = 2000)
frequencies_mz, PSD_mz = periodogram(loads[:, 5] - np.linspace(loads[0, 5], 
                                     loads[-1, 5], len(loads[:, 0])), fs, nfft = 2000)

#plt.figure(1)
#plt.plot(time_list, loads[:, 0])
#plt.figure(2)
#plt.plot(time_list, loads[:, 1])
#plt.figure(3)
#plt.plot(time_list, loads[:, 2])
#plt.figure(4)
#plt.plot(time_list, loads[:, 3])
#plt.figure(5)
#plt.plot(time_list, loads[:, 4])
#plt.figure(6)
#plt.plot(time_list, loads[:, 5])


#peak_fz = max(PSD_fz)
#peak_mz = max(PSD_mz)
#peak_fz = np.sort(PSD_fz)[-2::]
#peak_mz = np.sort(PSD_mz)[-2::]
index_peak_fz = find_peaks(PSD_fz)[0][0:9]
peak_fz = PSD_fz[index_peak_fz]
peak_frequency_fz1 = frequencies_fz[index_peak_fz]
index_peak_mz = find_peaks(PSD_mz)[0][0:9]
peak_mz = PSD_mz[index_peak_mz]
peak_frequency_mz1 = frequencies_mz[index_peak_mz]
#peak_frequency_fz1 = frequencies_fz[np.where(PSD_fz == peak_fz[1])[0][0]]
#peak_frequency_mz1 = frequencies_mz[np.where(PSD_mz == peak_mz[1])[0][0]]

# =============================================================================
#  Vibration analysis development 1
# =============================================================================
file_path = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/Chord_results/dust_post_out5/post_dat_loads_base_5.dat"
data = open(file_path, 'r')
data = data.read().splitlines(True)
loads3 = np.zeros((len(data[50:-50]), 6))
t0 = list(map(tryFloat, data[4].strip().split()))[0]
t1 = list(map(tryFloat, data[5].strip().split()))[0]
fs = 1/(t1-t0)
for index, line in enumerate(data[50:-50]):
    line_float = list(map(tryFloat, line.strip().split()))
    loads3[index, :] = line_float[1:7]


frequencies_fx3, PSD_fx3 = periodogram(loads3[:, 0], fs)
frequencies_fy3, PSD_fy3 = periodogram(loads3[:, 1], fs)
frequencies_fz3, PSD_fz3 = periodogram(loads3[:, 2], fs)
frequencies_mx3, PSD_mx3 = periodogram(loads3[:, 3], fs)
frequencies_my3, PSD_my3 = periodogram(loads3[:, 4], fs)
frequencies_mz3, PSD_mz3 = periodogram(loads3[:, 5], fs)

plt.figure(1+6)
plt.plot(frequencies_fx, PSD_fx)
plt.plot(frequencies_fx3, PSD_fx3)
plt.figure(2+6)
plt.plot(frequencies_fy, PSD_fy)
plt.plot(frequencies_fy3, PSD_fy3)
plt.figure(3+6)
plt.plot(frequencies_fz, PSD_fz)
plt.plot(frequencies_fz3, PSD_fz3)
plt.figure(4+6)
plt.plot(frequencies_mx, PSD_mx)
plt.plot(frequencies_mx3, PSD_mx3)
plt.figure(5+6)
plt.plot(frequencies_my, PSD_my)
plt.plot(frequencies_my3, PSD_my3)
plt.figure(6+6)
plt.plot(frequencies_mz, PSD_mz)
plt.plot(frequencies_mz3, PSD_mz3)


index_peak_fz3 = find_peaks(PSD_fz3)[0][0:9]
peak_fz3 = PSD_fz[index_peak_fz3]
peak_frequency_fz3 = frequencies_fz3[index_peak_fz3]
index_peak_mz3 = find_peaks(PSD_mz3)[0][0:9]
peak_mz3 = PSD_mz3[index_peak_mz3]
peak_frequency_mz3 = frequencies_mz3[index_peak_mz3]
#peak_fz3 = max(PSD_fz3)
#peak_mz3 = max(PSD_mz3)
#peak_fz = np.sort(PSD_fz)[-2::]
#peak_mz = np.sort(PSD_mz)[-2::]
#peak_frequency_fz3 = frequencies_fz[np.where(PSD_fz3 == peak_fz3)[0][0]]
#peak_frequency_mz3 = frequencies_mz[np.where(PSD_mz3 == peak_mz3)[0][0]]