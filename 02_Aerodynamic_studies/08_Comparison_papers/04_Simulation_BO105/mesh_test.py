#from package_mesh import mesh_main as mg
from mehs_mod import mesh_generator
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
    total_radius = 2
    radius = total_radius-0.35
    offset = 0.35
    pos_sweep = (0.938875-0.17)/(1-0.17)
    mesh_params = {
            "chords" : [0.121, 0.121, 0.121],
    #        "twists" : [0, 0.01, 0.03, 0.05],
            "twists" : [-5.3*3.14/180, 2.4*3.14/180],
            "sweeps" : [0, 0.0],
            "anhedral" : [0, 0.0],
            "airfoils_upper" : [[0.24452475, 0.17226059, 0.17017011, 0.16125327],
                                [0.24452475, 0.17226059, 0.17017011, 0.16125327]],
            "airfoils_lower" : [[-0.14466528, -0.1195113 , -0.08201633, -0.17325168,
                                 -0.08016758, -0.11144033], 
                                [-0.14466528, -0.1195113 , -0.08201633, -0.17325168,
                                 -0.08016758, -0.11144033]],
            "number_points_chord" : 10,
            "number_points_radial" : 15,
            "total_radius" : radius,
            "radial_section_pos" : [0, 1],
            "offset_radial" : offset
            }

    mesh, mesh_grid = mesh_generator(mesh_params)
    
    
    ax = plt.figure().add_subplot(projection='3d')
    ax.plot_wireframe(mesh_grid[0], mesh_grid[1], mesh_grid[2])
    
#    ax.set_box_aspect([1.0, 1.0, 1.0])
#    set_axes_equal(ax)