from mesh_generator import mesh_generator
from matplotlib import pyplot as plt
mesh_params = {
        "chords" : [0.3, 0.2, 0.1, 0.1],
        "twists" : [0.3, 0.2, 0.1, 0.1],
        "sweeps" : [0.3, 0.2, 0.1, 0.1],
        "anhedral" : [0.3, 0.2, 0.1, 0.1],
        "airfoils_upper" : [[0.3, 0.2, 0.1, 0.1], 
                            [0.3, 0.2, 0.1, 0.1], 
                            [0.3, 0.2, 0.1, 0.1],
                            [0.3, 0.2, 0.1, 0.1]],
        "airfoils_lower" : [[0.3, 0.2, 0.1, 0.1], 
                            [0.3, 0.2, 0.1, 0.1], 
                            [0.3, 0.2, 0.1, 0.1], 
                            [0.3, 0.2, 0.1, 0.1]],
        "number_points_chord" : 10,
        "number_points_span" : 20
        }
mesh = mesh_generator(mesh_params)

plt.plot(mesh[:,0], mesh[:,1], mesh[:,2])