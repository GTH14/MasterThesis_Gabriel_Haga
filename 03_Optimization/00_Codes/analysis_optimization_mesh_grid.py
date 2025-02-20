import numpy as np
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return 
with open("/home/HT/ge92sos/Results/03_Optimization/2025-02-20_18_15_33_input_files/18_15_33_input/mesh_grid_chord.txt", 'r') as file_chord:
    with open("/home/HT/ge92sos/Results/03_Optimization/2025-02-20_18_15_33_input_files/18_15_33_input/mesh_grid_radial.txt", 'r') as file_radial:
        with open("/home/HT/ge92sos/Results/03_Optimization/2025-02-20_18_15_33_input_files/18_15_33_input/mesh_grid_height.txt", 'r') as file_height:
            data_chord = file_chord.read().splitlines(True)
            data_radial = file_radial.read().splitlines(True)
            data_height = file_height.read().splitlines(True)
            mesh_chord = []
            mesh_radial = []
            mesh_height = []
            for index in range(len(data_chord)):
                mesh_chord.append(list(map(tryFloat, data_chord[index].strip().split())))
                mesh_radial.append(list(map(tryFloat, data_radial[index].strip().split())))
                mesh_height.append(list(map(tryFloat, data_height[index].strip().split())))
            mesh_chord = np.array(mesh_chord)
            mesh_height = np.array(mesh_height)
            mesh_radial = np.array(mesh_radial)
    
    ax = plt.figure().add_subplot(projection='3d')
    ax.plot_wireframe(mesh_chord, mesh_radial, mesh_height)
    plt.show()