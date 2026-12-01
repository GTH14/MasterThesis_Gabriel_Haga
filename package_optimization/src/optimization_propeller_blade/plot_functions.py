import optimization_propeller_blade.mesh_functions as mfun
import optimization_propeller_blade.analysis_functions as afun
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
    
def plot_mesh_thick_camber_coeffs(params, width, height, save_path, pitch_angle=0, show=True):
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
    ax.set_ylabel(r"$r \ [m]$")
    ax.set_zlabel(r"$z \ [m]$")
    set_axes_equal(ax)
    # Add a legend
    # ax.legend()

    # Show grid
    ax.grid(True)
    plt.savefig(save_path, backend = 'pgf')
    ax.view_init(elev=5, azim=90)
    plt.savefig(f"{save_path[:-4]}_xy.pdf", backend = 'pgf')
    ax.view_init(elev=0, azim=0)
    plt.savefig(f"{save_path[:-4]}_yz.pdf", backend = 'pgf')
    if show:
        plt.show()
    
def plot_radial_distributions(params, save_path, width = 9, height=6, show=True):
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

    fig_chord, ax_chord = plt.subplots(figsize=(width, height))
    ax_chord.plot(rad_points, chord_dist, linewidth = 2)
    ax_chord.set_title(r"Chord distribution")
    ax_chord.set_xlabel(r"$r/R [-]$")
    ax_chord.set_ylabel(r"\textbf{chord} $[m]$")
    ax_chord.grid(True)
    
    fig_sweep, ax_sweep = plt.subplots(figsize=(width, height))
    ax_sweep.plot(rad_points, sweep_dist, linewidth = 2)
    ax_sweep.set_title(r"Sweep distribution")
    ax_sweep.set_xlabel(r"$r/R [-]$")
    ax_sweep.set_ylabel(r"\textbf{quarter chord position} $[m]$")
    ax_sweep.invert_yaxis()
    ax_sweep.grid(True)
    
    fig_twist, ax_twist = plt.subplots(figsize=(width, height))
    ax_twist.plot(rad_points, twist_dist, linewidth = 2)
    ax_twist.set_title(r"Twist distribution")
    ax_twist.set_xlabel(r"$r/R [-]$")
    ax_twist.set_ylabel(r"\textbf{twist} $[m]$")
    ax_twist.grid(True)
    
    fig_anhedral, ax_anhedral = plt.subplots(figsize=(width, height))
    ax_anhedral.plot(rad_points, anhedral_dist, linewidth = 2)
    ax_anhedral.set_title(r"Anhedral distribution")
    ax_anhedral.set_xlabel(r"$r/R [-]$")
    ax_anhedral.set_ylabel(r"\textbf{vertical positions} $[m]$")
    ax_anhedral.grid(True)
    # ax_anhedral.set_title(r"Radial distributions")
    
    # fig, ax = plt.subplots(2, 2, figsize=(width, height))
    
    # ax[0, 0].plot(rad_points, chord_dist, color="r", linewidth = 2)
    # ax[0, 0].set_title(r"Chord distribution")
    # ax[0, 0].set_xlabel(r"$r/R [-]$")
    # ax[0, 0].set_ylabel(r"\textbf{chord} $[m]$")
    # ax[0, 0].grid(True)
    
    # ax[0, 1].plot(rad_points, sweep_dist, color="r", linewidth = 2)
    # ax[0, 1].set_title(r"Sweep distribution")
    # ax[0, 1].set_xlabel(r"$r/R [-]$")
    # ax[0, 1].set_ylabel(r"\textbf{quarter chord position} $[m]$")
    # ax[0, 1].invert_yaxis()
    # ax[0, 1].grid(True)
    
    # ax[1, 0].plot(rad_points, twist_dist,color="r", linewidth = 2)
    # ax[1, 0].set_title(r"Twist distribution")
    # ax[1, 0].set_xlabel(r"$r/R [-]$")
    # ax[1, 0].set_ylabel(r"\textbf{twist} $[^{\circ}]$")
    # ax[1, 0].grid(True)
    
    
    # ax[1, 1].plot(rad_points, anhedral_dist, color="r", linewidth = 2)
    # ax[1, 1].set_title(r"Anhedral distribution")
    # ax[1, 1].set_xlabel(r"$r/R [-]$")
    # ax[1, 1].set_ylabel(r"\textbf{vertical positions} $[m]$")
    # ax[1, 1].grid(True)
    # ax.set_title(r"Radial distributions")

    
    fig_chord.savefig(save_path+"chord.pdf", backend = 'pgf')
    fig_sweep.savefig(save_path+"sweep.pdf", backend = 'pgf')
    fig_twist.savefig(save_path+"twist.pdf", backend = 'pgf')
    fig_anhedral.savefig(save_path+"anhedral.pdf", backend = 'pgf')
    if show:
        plt.show()
def plot_radial_distributions_multi(params_list, save_path, labels=None, width=9, height=6, show=True):
    import matplotlib.pyplot as plt
    import numpy as np
    
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "font.size": 16
    })
    
    num_rad_points = 100
    rad_points = np.linspace(0, 1, num_rad_points)
    if labels is None:
        labels = [f"params {i+1}" for i in range(len(params_list))]
        
    fig_chord, ax_chord = plt.subplots(figsize=(width, height))
    fig_sweep, ax_sweep = plt.subplots(figsize=(width, height))
    fig_twist, ax_twist = plt.subplots(figsize=(width, height))
    fig_anhedral, ax_anhedral = plt.subplots(figsize=(width, height))

    for i, params in enumerate(params_list):
        weights_chord = params["chords"]
        weights_twist = params["twists"]
        weights_anhedral = params["anhedral"]
        weights_sweep = params["sweeps"]

        chord_dist = mfun.create_curve_bspline(weights_chord, num_rad_points)
        twist_dist = 180/np.pi*mfun.create_curve_bspline(weights_twist, num_rad_points)
        anhedral_dist = mfun.create_curve_bspline(weights_anhedral, num_rad_points)
        sweep_dist = mfun.create_curve_bspline(weights_sweep, num_rad_points)

        ax_chord.plot(rad_points, chord_dist, linewidth=2, label=labels[i])
        ax_sweep.plot(rad_points, sweep_dist, linewidth=2, label=labels[i])
        ax_twist.plot(rad_points, twist_dist, linewidth=2, label=labels[i])
        ax_anhedral.plot(rad_points, anhedral_dist, linewidth=2, label=labels[i])

    ax_chord.set_title(r"Chord distribution")
    ax_chord.set_xlabel(r"$r/R [-]$")
    ax_chord.set_ylabel(r"\textbf{chord} $[m]$")
    ax_chord.grid(True)
    ax_chord.legend(fontsize=12)

    ax_sweep.set_title(r"Sweep distribution")
    ax_sweep.set_xlabel(r"$r/R [-]$")
    ax_sweep.set_ylabel(r"\textbf{quarter chord position} $[m]$")
    ax_sweep.invert_yaxis()
    ax_sweep.grid(True)
    ax_sweep.legend(fontsize=12)

    ax_twist.set_title(r"Twist distribution")
    ax_twist.set_xlabel(r"$r/R [-]$")
    ax_twist.set_ylabel(r"\textbf{twist} $[^{\circ}]$")
    ax_twist.grid(True)
    ax_twist.legend(fontsize=12)

    ax_anhedral.set_title(r"Anhedral distribution")
    ax_anhedral.set_xlabel(r"$r/R [-]$")
    ax_anhedral.set_ylabel(r"\textbf{vertical positions} $[m]$")
    ax_anhedral.grid(True)
    ax_anhedral.legend(fontsize=12)

    fig_chord.savefig(save_path+"chord.pdf", backend='pgf')
    fig_sweep.savefig(save_path+"sweep.pdf", backend='pgf')
    fig_twist.savefig(save_path+"twist.pdf", backend='pgf')
    fig_anhedral.savefig(save_path+"anhedral.pdf", backend='pgf')

    if show:
        plt.show()

def plot_airfoils_sec(params, save_path, width=8, height=6, show=True):
    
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
        ax.set_ylabel(r"$z/c [-]$")
        ax.set_title(r"\textbf{Airfoil section at }"+r"$\mathbf{r/R}=$ "+rf"$ \mathbf{ {radial_section_pos[section]}}$" )
        ax.grid(True)
        ax.axis("equal")
        ax.set_ylim([-0.2, 0.3])
        fig.savefig(f"{save_path[:-4]}_{section}.pdf", backend = 'pgf')
    if show:
        plt.show()
def plot_airfoils_sec_multi_separate_figs(
    params_list, save_path, labels=None, width=8, height=6, show=True
):
    import matplotlib.pyplot as plt
    import numpy as np

    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "font.size": 16
    })

    number_chords_generate = 100
    n_params = len(params_list)
    n_sections = len(params_list[0]["radial_section_pos"])
    if labels is None:
        labels = [f"params {i+1}" for i in range(n_params)]

    # Use tab10 for up to 10 params, else generate more colors
    if n_params <= 10:
        colors = plt.cm.tab10.colors
    else:
        colors = plt.cm.rainbow(np.linspace(0, 1, n_params))

    for section in range(n_sections):
        fig, ax = plt.subplots(figsize=(width, height))
        for i, params in enumerate(params_list):
            thick_weights = params["thickness"]
            camber_weights = params["camber"]
            radial_section_pos = params["radial_section_pos"]

            camber_line, thickness, chord_pos_normalized = mfun.cst_thick_camber(
                thick_weights[section], camber_weights[section], number_chords_generate + 1
            )
            lower_surf = camber_line[1:] - thickness[1:]/2
            upper_surf = camber_line + thickness/2

            # Both upper and lower surfaces in same color, label only upper for legend
            ax.plot(chord_pos_normalized[1:], lower_surf, color=colors[i], alpha=0.9)
            ax.plot(chord_pos_normalized, upper_surf, color=colors[i], alpha=0.9, label=labels[i])

        ax.set_xlabel(r"$x/c [-]$")
        ax.set_ylabel(r"$z/c [-]$")
        ax.set_title(rf"\textbf{{Airfoil section at }} $r/R = {radial_section_pos[section]:.2f}$")
        ax.grid(True)
        ax.axis("equal")
        ax.set_ylim([-0.2, 0.3])
        ax.legend()
        fig.tight_layout()
        # Save each section as its own file
        fig.savefig(f"{save_path[:-4]}_section{section}.pdf", backend='pgf')
        if show:
            plt.show()
        plt.close(fig)  # Close after each to avoid memory issues


def plot_loads_time(file_path, save_path, *args, angle_step_opt = False, width=18, height=12, show=True):
    plt.rcParams.update({
        "text.usetex": True,
        "font.family": "serif",
        "font.size": 12
    })
    
    loads, times = afun.load_extract(file_path)
    if angle_step_opt:
        rps = args[0]/60
        angles = 360*times*rps
    dict_fig = {}
    fig, ax = plt.subplots(2, 3, figsize=(width, height))
    ax = ax.flatten()
    loads_name = ['Force in X', 'Force in Y', 'Force in Z', 'Moment in X', 'Moment in Y', 'Moment in Z']
    loads_units = ["N", "N.m"]
    for iter in range(len(loads[0])):
        if not(angle_step_opt):
            ax[iter].plot(times, loads[:, iter])
            ax[iter].set_xlabel(r"\textbf{time} $[s]$")
        else:
            ax[iter].plot(angles, loads[:, iter])
            ax[iter].set_xlabel(r"\textbf{angle} $[^\circ]$")
        if iter < 3:
            loads_unit = loads_units[0]
        else:
            loads_unit = loads_units[1]
        ax[iter].set_ylabel(fr"{loads_name[iter]} $[{loads_unit}]$")
        ax[iter].grid(True)
    
    fig.suptitle(r"\textbf{Loads time history}", fontsize=24)
    dict_fig["figs"] = fig
    dict_fig["axis"] = ax 
    fig.savefig(save_path, backend = 'pgf')
    if show:
        plt.show()
    
    return dict_fig
    