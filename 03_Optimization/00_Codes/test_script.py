import numpy as np
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []
file_path = "/home/HT/ge92sos/Results/Test/dust_post_out/post_dat_acoustic-"
average_SPL = np.zeros((101,1))
counter = 0
for timestep in range(1, 102):
    data = open(file_path+str(timestep)+".dat", "r")
    data = data.read().splitlines(True)
    ambient_pressure = list(map(tryFloat, data[2].strip().split()))
    ambient_pressure = ambient_pressure[2]
    area_list = np.zeros((len(data[4:]),1))
    acoustic_pressure_list = np.zeros((len(data[4:]),1))
    positions_list = np.zeros((len(data[4:]), 3))
#    SPL_list = np.zeros((len(data[4:]),1))
    pressure0 = 20e-6
    for index, line in enumerate(data[4:]):
        line_float = list(map(tryFloat, line.strip().split()))
        
#        acoustic_pressure = line_float[8] - ambient_pressure
        acoustic_pressure_list[index] = np.abs(line_float[8] - ambient_pressure)
        area_list[index] = line_float[6]
        positions_list[index,:] = line_float[:3]
#        if acoustic_pressure != 0:
#            SPL_list[index] = 20*np.log10(np.abs(acoustic_pressure/pressure0))
#        else:
#            SPL_list[index] = 0
#    if timestep<5:
#        ax = plt.figure(timestep).add_subplot(projection='3d')
#        ax.scatter(positions_list[:,0], positions_list[:,1], positions_list[:,2])
    average_SPL[counter] = 20*np.log10(np.matmul(np.transpose(area_list), 
               acoustic_pressure_list)/np.sum(area_list)/pressure0)
#    average_SPL[counter] = np.mean(SPL_list)
    counter += 1
    
