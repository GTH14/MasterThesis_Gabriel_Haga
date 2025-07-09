import optimization_propeller_blade.mesh_functions as mfun
import numpy as np
import matplotlib.pyplot as plt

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
    
def plot_mesh_thick_camber_coeffs(params, width, height, save_file_name, pitch_angle=0):
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "font.size": 14
    })
    mesh_res, mesh_res_grid_format = mfun.mesh_generator_thick_camber_coeffs(params, pitch_angle=pitch_angle)

    ax =  plt.figure(figsize=(width, height)).add_subplot(projection='3d')
    # fig.canvas.manager.window.wm_geometry(f"{args.figwidth}x{args.figheight}")
    ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
    ax.set_title(r"\textbf{Optimal blade geometry}")
    ax.set_xlabel(r"$x \ [m]$")
    ax.set_ylabel(r"$y \ [m]$")
    ax.set_zlabel(r"$z \ [m]$")
    set_axes_equal(ax)
    # Add a legend
    # ax.legend()

    # Show grid
    ax.grid(True)
    plt.savefig(save_file_name, backend = 'pgf')
    ax.view_init(elev=5, azim=90)
    plt.savefig(f"{save_file_name[:-4]}_xy.pdf", backend = 'pgf')
    ax.view_init(elev=0, azim=0)
    plt.savefig(f"{save_file_name[:-4]}_yz.pdf", backend = 'pgf')
    plt.show()
    
def plot_radial_distributions(params, save_file_name, width = 12, height=16):
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "font.size": 16
    })
    
    weights_chord = params["chords"]
    weights_twist = params["twists"]
    weights_anhedral = params["anhedral"]
    weights_sweep = params["sweeps"]
    
    
    num_rad_points = 100
    rad_points = np.linspace(0, 1, num_rad_points)

    chord_dist = mfun.create_curve_bspline(weights_chord, num_rad_points)
    twist_dist = 180/np.pi*mfun.create_curve_bspline(weights_twist, num_rad_points)
    anhedral_dist = mfun.create_curve_bspline(weights_anhedral, num_rad_points)
    sweep_dist = mfun.create_curve_bspline(weights_sweep, num_rad_points)

    fig, ax = plt.subplots(2, 2, figsize=(width, height))
    
    ax[0, 0].plot(rad_points, chord_dist, color="r", linewidth = 2)
    ax[0, 0].set_title(r"Chord distribution")
    ax[0, 0].set_xlabel(r"$y/R [-]$")
    ax[0, 0].set_ylabel(r"\textbf{chord} $[m]$")
    ax[0, 0].grid(True)
    
    ax[0, 1].plot(rad_points, sweep_dist, color="r", linewidth = 2)
    ax[0, 1].set_title(r"Quarter chord position distribution")
    ax[0, 1].set_xlabel(r"$y/R [-]$")
    ax[0, 1].set_ylabel(r"\textbf{quarter chord position} $[m]$")
    ax[0, 1].grid(True)
    
    ax[1, 0].plot(rad_points, twist_dist,color="r", linewidth = 2)
    ax[1, 0].set_title(r"Twist distribution")
    ax[1, 0].set_xlabel(r"$y/R [-]$")
    ax[1, 0].set_ylabel(r"\textbf{twist} $[^{\circ}]$")
    ax[1, 0].grid(True)
    
    
    ax[1, 1].plot(rad_points, anhedral_dist, color="r", linewidth = 2)
    ax[1, 1].set_title(r"Anhedral distribution")
    ax[1, 1].set_xlabel(r"$y/R [-]$")
    ax[1, 1].set_ylabel(r"\textbf{anhedral} $[^{\circ}]$")
    ax[1, 1].grid(True)
    # ax.set_title(r"Radial distributions")

    
    fig.savefig(save_file_name, backend = 'pgf')
    plt.show()
    
def plot_airfoils_sec(params, save_file_name, width=12, height=7):
    
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "font.size": 16
    })
    
    radial_section_pos = params["radial_section_pos"]
    thick_weights = params["thickness"]
    camber_weights = params["camber"]
    
    number_chords_generate = 100

    # chord_normalized_pos = np.linspace(0, 1, number_chords_generate+1)

    lower_surf = np.ones((number_chords_generate, len(radial_section_pos)))
    upper_surf = np.ones((number_chords_generate +1,len(radial_section_pos)))

    for section in range(len(radial_section_pos)):
        camber_line, thickness, chord_pos_normalized = mfun.cst_thick_camber(thick_weights[section], camber_weights[section], number_chords_generate+1)
        lower_surf[:,section] = camber_line[1:] - thickness[1:]/2
        upper_surf[:,section] = camber_line + thickness/2

        fig, ax = plt.subplots(figsize=(width, height))
        # plt.figure(section)
        ax.plot(chord_pos_normalized[1:], lower_surf[:,section], "b")
        ax.plot(chord_pos_normalized, upper_surf[:,section], "b")
        ax.set_xlabel(r"$x/c [-]$")
        ax.set_ylabel(r"$y/c [-]$")
        ax.set_title(r"\textbf{Airfoil section at }"+rf"$ \mathbf{ {radial_section_pos[section]}}$"+r" $\mathbf{y/R}$" )
        ax.grid(True)
        ax.axis("equal")
        ax.set_ylim([-0.2, 0.3])
        fig.savefig(f"{save_file_name[:-4]}_{section}.pdf", backend = 'pgf')
    plt.show()