#from package_mesh import mesh_main as mg
from optimization_propeller_blade import mesh_functions as mf
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np
def set_axes_equal(ax):
    """
    Make axes of 3D plot have equal scale so that spheres appear as spheres,
    cubes as cubes, etc.

    Input
      ax: a matplotlib axis, e.g., as output from plt.gca().
    """

    x_limits = ax.get_xlim3d()
    y_limits = ax.get_ylim3d()
    z_limits = ax.get_zlim3d()

    x_range = abs(x_limits[1] - x_limits[0])
    x_middle = np.mean(x_limits)
    y_range = abs(y_limits[1] - y_limits[0])
    y_middle = np.mean(y_limits)
    z_range = abs(z_limits[1] - z_limits[0])
    z_middle = np.mean(z_limits)

    # The plot bounding box is a sphere in the sense of the infinity
    # norm, hence I call half the max range the plot radius.
    plot_radius = 0.5*max([x_range, y_range, z_range])

    ax.set_xlim3d([x_middle - plot_radius, x_middle + plot_radius])
    ax.set_ylim3d([y_middle - plot_radius, y_middle + plot_radius])
    ax.set_zlim3d([z_middle - plot_radius, z_middle + plot_radius])
if __name__ == '__main__':   
    total_radius = 0.103
    radius = total_radius - 0.01
    offset = 0.01
    pos1 = (0.02-offset)/radius
    pos_sweep = (0.938875-0.17)/(1-0.17)
    mesh_params = {
#            "chords" : [ 0.02012726,  0.02411885,  0.05425498, -0.01174869,  0.03738836,
#                        0.01652767,  0.00957422,  0.01878077,  0.01224084],
##            "chords" : [0.2, 0.2],
##            "twists" : [0, 0, 0],
#            "twists" : [-0.4328111 , -0.28827069, -0.74262224,  0.25796101, -0.69356113,
#                        -0.03607709, -0.26916929, -0.19037589, -0.16346842],
            "chords" : [0.0200658 , 0.03655162, 0.02395302, 0.01437965, 0.01753205,
                        0.0163425 , 0.01246676],
            "twists" : [-0.43330032, -0.38101795, -0.31500218, -0.30741125, -0.2215414 ,
                        -0.23208435, -0.18042127],
            "sweeps" : [0, 0, 0],
            "anhedral" : [0, 0.0, 0.0],
            "airfoils_upper" : [[0.25374665, 0.26294999, 0.24092025, 0.25707778],
                                [0.12653061, 0.20873626, 0.1129196 , 0.2945723 , 0.10151837,
                                 0.25771754, 0.2244591 ],
                                [0.12653061, 0.20873626, 0.1129196 , 0.2945723 , 0.10151837,
                                 0.25771754, 0.2244591 ],],
            "airfoils_lower" : [[-0.20161191, -0.13982113, -0.13190429, -0.11624879],
                                [-0.10623434, -0.00613739, -0.01073507,  0.04907101,  0.03577887,
                                 0.08319845,  0.06246967],
                                [-0.10623434, -0.00613739, -0.01073507,  0.04907101,  0.03577887,
                                 0.08319845,  0.06246967]],
            "number_points_chord" : 15,
            "number_points_radial" : 20,
            "total_radius" : radius,
            "radial_section_pos" : [0, pos1, 1],
            "offset_radial" : offset
            }
    
    mesh, mesh_grid = mf.mesh_generator_airfoil_coeffs_mod_prop(mesh_params)
    
    x_40 = np.zeros((20,))
    y_40 = np.linspace(0, total_radius, 20)
    z_40 = np.zeros((20,))
    
    
    ax = plt.figure().add_subplot(projection='3d')
    ax.plot_wireframe(mesh_grid[0], mesh_grid[1], mesh_grid[2])
    ax.plot(x_40,y_40, z_40)
    ax.set_box_aspect([1.0, 1.0, 1.0])
    set_axes_equal(ax)