import os
import csv
import numpy as np
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []
    
#file_path = "/home/HT/ge92sos/Results/03_Optimization/2025-03-03__18_05_46_optimization_results"
#file_name = "output.dat"
#
#with open(os.path.join(file_path, file_name),  newline='') as output_file:
#    output = csv.reader(output_file, delimiter=',')
##    output = output[1:]
#    vibration_index = []
#    thrust = []
#    for index, line in enumerate(output):
#        if len(line) == 1:
#            continue
#        vibration_index.append(tryFloat(line[0]))
#        thrust.append(tryFloat(line[1]))
#    thrust = np.array(thrust)
#    vibration_index = np.array(vibration_index)
#iteration = np.linspace(1, len(vibration_index), len(vibration_index))
#
#plt.figure(1)
#plt.scatter(iteration, vibration_index)
#plt.figure(2)
#plt.scatter(iteration, thrust)
#plt.hlines(6500, 0, 175, colors = 'r')
#plt.show()
#
#index_above_min_thrust = np.where(thrust >= 6500.0)[0]
#thrust_constrained = thrust[index_above_min_thrust]
#vibe_index_constrained = vibration_index[index_above_min_thrust]
#
#min_vibe_index = min(vibe_index_constrained)
#index_min_vibe = np.where(vibe_index_constrained == min_vibe_index)[0][0]
#plt.figure(3)
#plt.scatter(index_above_min_thrust, vibe_index_constrained)
#plt.scatter(index_min_vibe, min_vibe_index)
#plt.figure(4)
#plt.scatter(index_above_min_thrust, thrust_constrained)
##plt.hlines(6500, 0, 175, colors = 'r')
#plt.show()

# =============================================================================
# 
# =============================================================================

file_path = "/home/HT/ge92sos/Results/03_Optimization/2025-03-03__18_05_46_optimization_results/Input_files/2025-03-03__20_26_47_input"
file_name = "blade_mesh_rr.dat"

with open(os.path.join(file_path, file_name), 'r') as file_mesh:
    file_mesh = file_mesh.read().splitlines(True)
    mesh = np.zeros((len(file_mesh),3))
    for index, line in enumerate(file_mesh):
        mesh[index, :] = list(map(tryFloat, line.strip().split()))
    
    number_points_chord = 20
    number_points_radial = 10
    mesh_grid = (np.reshape(mesh[:, 0], (number_points_radial,2*number_points_chord+1)),
                  np.reshape(mesh[:, 1], (number_points_radial,2*number_points_chord+1)),
                  np.reshape(mesh[:, 2], (number_points_radial,2*number_points_chord+1)))
    ax = plt.figure().add_subplot(projection='3d')
    ax.plot_wireframe(mesh_grid[0], mesh_grid[1], mesh_grid[2])
    