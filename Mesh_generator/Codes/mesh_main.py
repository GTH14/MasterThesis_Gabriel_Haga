import numpy as np
from mesh_generator import mesh_generator
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
from auxiliary_functions import create_connectivity_matrix
mesh_params = {
        "chords" : [0.3, 0.3, 0.3, 0.3],
        "twists" : [0, 3.14/6, 3.14/3, 3.14/2],
#        "twists" : [0, 0, 0, 0],
        "sweeps" : [0, 0.0, 0., 0.],
        "anhedral" : [0, 0, 0, 0],
        "airfoils_upper" : [[0.206, 0.2728, 0.2292], 
                            [0.206, 0.2728, 0.2292],
                            [0.206, 0.2728, 0.2292],
                            [0.206, 0.2728, 0.2292]],
        "airfoils_lower" : [[-0.1294, -0.0036, -0.0666], 
                            [-0.1294, -0.0036, -0.0666],
                            [-0.1294, -0.0036, -0.0666],
                            [-0.1294, -0.0036, -0.0666]],
        "number_points_chord" : 10,
        "number_points_radial" : 25,
        "total_radius" : 2
        }
mesh_res, mesh_res_grid_format = mesh_generator(mesh_params)

connectivty_matrix = create_connectivity_matrix(mesh_params["number_points_chord"],
                                                mesh_params["number_points_radial"])


ax = plt.figure().add_subplot(projection='3d')
#ax.plot_surface(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#ax.scatter(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
def mesh_files(params, name_file):
    mesh_res = mesh_generator(params)
    connectivty_matrix = create_connectivity_matrix(params["number_points_chord"],
                                                params["number_points_radial"])
    
    np.savetxt(f"{name_file}_rr.dat", mesh_res, fmt=['%.3f', '%.3f', '%.3f'])
    np.savetxt(f"{name_file}_ee.dat", connectivty_matrix, fmt=['%.3f', '%.3f', '%.3f', '%.3f'])
    pass