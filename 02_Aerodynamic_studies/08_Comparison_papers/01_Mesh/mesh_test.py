#from package_mesh import mesh_main as mg
from mehs_mod import mesh_generator_mod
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
    mesh_params = {
            "chords" : [0.1693, 0.1693, 0.1693, 0.1693],
    #        "twists" : [0, 0.01, 0.03, 0.05],
            "twists" : [0*3.14/180, 0*3.14/180, 0*3.14/180, 0*3.14/180],
    #        "sweeps" : [0, 0.0, 0, 0],
            "anhedral" : [0, 0.0, 0.0],
            "airfoils_upper" : [[0.17816691, 0.11561481, 0.15142052, 0.10244963], 
                                [0.17816691, 0.11561481, 0.15142052, 0.10244963],
                                [0.24580385, 0.11315746, 0.19212642, 0.11122005],
                                [0.24580385, 0.11315746, 0.19212642, 0.11122005],
                                [0.17816691, 0.11561481, 0.15142052, 0.10244963], 
                                [0.17816691, 0.11561481, 0.15142052, 0.10244963]],
            "airfoils_lower" : [[-0.1409259,  -0.06101279, -0.12751875, -0.0547071], 
                                [-0.1409259,  -0.06101279, -0.12751875, -0.0547071],
                                [-0.17157349,  0.10450634, -0.46387441,  0.70541842, 
                                 -1.21213908,  1.19863525, -1.12368777,  0.56098015,
                                 -0.3262437,  -0.01310092, -0.02706377],
                                [-0.17157349,  0.10450634, -0.46387441,  0.70541842, 
                                 -1.21213908,  1.19863525, -1.12368777,  0.56098015,
                                 -0.3262437,  -0.01310092, -0.02706377],
                                [-0.1409259,  -0.06101279, -0.12751875, -0.0547071], 
                                [-0.1409259,  -0.06101279, -0.12751875, -0.0547071]],
            "number_points_chord" : 20,
            "number_points_radial" : 35,
            "total_radius" : 6.5432,
            "radial_section_pos" : [0, 0.3125, 0.375, 0.775, 0.83125, 1],
            "offset_radial" : 1.6358
            }
    radial_dist = np.linspace(0, np.pi/2, mesh_params["number_points_radial"])
    radial_dist = np.sin(radial_dist)
    sweep_dist = np.zeros((1,mesh_params["number_points_radial"]))
    index_sweep = np.argwhere(radial_dist-0.90625>=0)
    sweep_dist[0,index_sweep[0][0]:] = np.sin(20*np.pi/180)*(mesh_params["total_radius"])*(radial_dist[index_sweep[0][0]:] - 0.90625)
    sweep_dist = np.transpose(sweep_dist)
    mesh, mesh_grid, pass_1 = mesh_generator_mod(mesh_params, sweep_dist)
    
    
    ax = plt.figure().add_subplot(projection='3d')
    ax.plot_wireframe(mesh_grid[0], mesh_grid[1], mesh_grid[2])
    
    ax.set_box_aspect([1.0, 1.0, 1.0])
    set_axes_equal(ax)