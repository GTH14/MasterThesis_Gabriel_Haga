
from mesh_generator import mesh_generator
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d

mesh_params = {
        "chords" : [0.3, 0.3, 0.3, 0.3],
        "twists" : [0, 0.01, 0.03, 0.03],
        "sweeps" : [0.2, 0.2, 0.2, 0.2],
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
        "number_points_radial" : 20,
        "total_radius" : 2
        }
mesh_res, mesh_res_grid_format = mesh_generator(mesh_params)


ax = plt.figure().add_subplot(projection='3d')
ax.plot_surface(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#ax.scatter(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])