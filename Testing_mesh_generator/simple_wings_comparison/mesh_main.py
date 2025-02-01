import numpy as np
from mesh_generator import mesh_generator
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
from auxiliary_functions import create_connectivity_matrix
# mesh_params = {
#        "chords" : [0.3, 0.3, 0.3, 0.3],

#        "twists" : [0, 0.01, 0.03, 0.05],
#     #    "twists" : [0, 30*3.14/180, 60*3.14/180, 90*3.14/180],
#        "sweeps" : [0, 0.15, 0.3, 0.45],
#     #    "anhedral" : [3.14*45/180, 3.14*45/180, 3.14*45/180, 3.14*45/180],
#        "anhedral" : [0, 0, 0, 0],
#        "airfoils_upper" : [[0.170374, 0.160207, 0.143643, 0.166426, 0.110476, 0.179433], 
#                            [0.170374, 0.160207, 0.143643, 0.166426, 0.110476, 0.179433],
#                            [0.170374, 0.160207, 0.143643, 0.166426, 0.110476, 0.179433],
#                            [0.170374, 0.160207, 0.143643, 0.166426, 0.110476, 0.179433]],
#        "airfoils_lower" : [[-0.170374, -0.160207, -0.143643, -0.166426, -0.110476, -0.179433], 
#                            [-0.170374, -0.160207, -0.143643, -0.166426, -0.110476, -0.179433],
#                            [-0.170374, -0.160207, -0.143643, -0.166426, -0.110476, -0.179433],
#                            [-0.170374, -0.160207, -0.143643, -0.166426, -0.110476, -0.179433]],
#        "number_points_chord" : 8,
#        "number_points_radial" : 15,
#        "total_radius" : 2
#        }
# mesh_res, mesh_res_grid_format = mesh_generator(mesh_params)

# connectivty_matrix = create_connectivity_matrix(mesh_params["number_points_chord"],
#                                                mesh_params["number_points_radial"])


# ax = plt.figure().add_subplot(projection='3d')
# ax.plot_surface(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
# ax.axis('equal')
# plt.show()
# #ax.scatter(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
# #ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])

def mesh_files(params, name_file):
    mesh_res, mesh_res_grid_format = mesh_generator(params)
    connectivty_matrix = create_connectivity_matrix(params["number_points_chord"],
                                                params["number_points_radial"])
#    ax = plt.figure().add_subplot(projection='3d')
#    ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
    #ax.plot_surface(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
    #ax.scatter(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
    np.savetxt(f"{name_file}rr.dat", mesh_res, fmt=['%.3f', '%.3f', '%.3f'])
    np.savetxt(f"{name_file}ee.dat", connectivty_matrix, fmt=['%d', '%d', '%d', '%d'])
    pass
