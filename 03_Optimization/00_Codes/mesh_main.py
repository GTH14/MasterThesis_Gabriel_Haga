import numpy as np
from mesh_generator import mesh_generator
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
from auxiliary_functions import create_connectivity_matrix
#mesh_params = {
#        "chords" : [0.1, 0.1, 0.1, 0.1],
##        "twists" : [0, 0.01, 0.03, 0.05],
#        "twists" : [0*3.14/180, 5*3.14/180, 10*3.14/180, 15*3.14/180],
#        "sweeps" : [0, 0.0, 0, 0],
#        "anhedral" : [0, 0, 0, 0],
#        "airfoils_upper" : [[0.206, 0.2728, 0.2292], 
#                            [0.206, 0.2728, 0.2292],
#                            [0.206, 0.2728, 0.2292],
#                            [0.206, 0.2728, 0.2292]],
#        "airfoils_lower" : [[-0.1294, -0.0036, -0.0666], 
#                            [-0.1294, -0.0036, -0.0666],
#                            [-0.1294, -0.0036, -0.0666],
#                            [-0.1294, -0.0036, -0.0666]],
#        "number_points_chord" : 3,
#        "number_points_radial" : 5,
#        "total_radius" : 1,
#        "radial_section_pos" : [0, 1/3, 2/3, 1],
#        "offset_radial" : 0.284
#        }
#mesh_res, mesh_res_grid_format, pass_test = mesh_generator(mesh_params)
##
#connectivty_matrix = create_connectivity_matrix(mesh_params["number_points_chord"],
#                                                mesh_params["number_points_radial"])
#
#
#ax = plt.figure().add_subplot(projection='3d')
#ax.plot_surface(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#ax.scatter(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])

def mesh_files(params, name_file, save_folder):
# =============================================================================
#     Runs all the necessary function to define the mesh (rr and ee matrices)
#    and save them in dat files
#    Inputs:
#    -params: dictionary
#       Contains the parameters necessary to generate the meshgrid
#    - name_file: string
#       The name used before the rr.dat and ee.dat
#    Outputs:
#    -mesh_res: list or array numpy
#       Positions of the points that define the mesh
#    -mesh_res_grid_format: tuple
#       Contains the mesh informations arranged in the meshgrid format
#    -connectivity_matrix: list or array numpy
#       List of the indices that define a element on the mesh
# =============================================================================
    mesh_res, mesh_res_grid_format, pass_test = mesh_generator(params)
    connectivty_matrix = create_connectivity_matrix(params["number_points_chord"],
                                                params["number_points_radial"])
#    ax = plt.figure().add_subplot(projection='3d')
#    ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#    plt.show()
    #ax.plot_surface(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
    #ax.scatter(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#    if mesh_res_grid_format[2,]-mesh_res_grid_format[2]
    np.savetxt(f"{save_folder}/{name_file}rr.dat", mesh_res, fmt=['%.15f', '%.15f', '%.15f'])
    np.savetxt(f"{save_folder}/{name_file}ee.dat", connectivty_matrix, fmt=['%d', '%d', '%d', '%d'])
    return mesh_res, mesh_res_grid_format, connectivty_matrix, pass_test
