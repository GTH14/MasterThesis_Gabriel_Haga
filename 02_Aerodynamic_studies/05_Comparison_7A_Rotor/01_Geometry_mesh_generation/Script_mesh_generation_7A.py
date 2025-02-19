import numpy as np
from matplotlib import pyplot as plt
from scipy.interpolate import interpn
from auxiliary_functions import rotate_function,cst_airfoil, cst_spanwise_dist, connecting_te, correct_pitch_angle

#from mesh_generator import mesh_generator_mod
def mesh_generator_mod(params, twist_dist):
# =============================================================================
#     Function mesh generator:
#     Using parameters within a dictionary
#         Inputs:
#             -params: dictionary
#             contains the parameters needed to create the mesh
    
#         Outputs:
#             -mesh_final: list or numpy array
#                 it contains the position at the standard coordinates and following the 
#                 format to create the rr.dat file
    
#             -mesh_final_grid_format: list or numpy array
#                 it contains the position at the standard coordinates and following the
#                 meshgrid format, so it is possible to plot and visualize it
# 
#        
# =============================================================================
# =============================================================================
#     Defining the parameters using the dictionary input
# =============================================================================

    chord_control_points = params["chords"]
    quarter_pos_control_points = params["sweeps"]
    anhedral_control_points = params["anhedral"]
    airfoils_upper = params["airfoils_upper"]
    airfoils_lower = params["airfoils_lower"]
    
    number_points_chord = params["number_points_chord"]
    number_points_radial = params["number_points_radial"]
    
    total_radius = params["total_radius"]
    
    radial_section_pos = params["radial_section_pos"]
    offset_radial = params["offset_radial"]
# =============================================================================
#     Creating some auxiliary variables
# =============================================================================
    N1 = 0
    N2 = 0
    number_chords_generate = 150
    number_radial_generate = 300
    radius_normalized_pos = np.linspace(0, 1, number_radial_generate)
    zeta = np.linspace(0, 2*np.pi, 2*number_chords_generate+1)
    chord_normalized_pos = 0.5*(np.cos(zeta) + 1)
    
    lower_surf = np.ones((number_chords_generate, len(radial_section_pos)))
    upper_surf = np.ones((number_chords_generate +1,len(radial_section_pos)))
    
# =============================================================================
#   Calculating the distributions and the airfoil shape
# =============================================================================
    chord_dist = cst_spanwise_dist(chord_control_points, radius_normalized_pos, N1, N2)
    quarter_chord_pos = cst_spanwise_dist(quarter_pos_control_points, radius_normalized_pos, N1, N2)
#    quarter_chord_pos = np.concatenate(([0], quarter_chord_pos[1::]))
    
    anhedral_dist = cst_spanwise_dist(anhedral_control_points, radius_normalized_pos, N1, N2)
    
#    twist_dist = twist_dist*180/(np.pi)
    anhedral_dist = anhedral_dist*180/(np.pi)
    
    for section in range(len(radial_section_pos)):
        lower_surf[:,section], upper_surf[:,section]  = cst_airfoil(airfoils_lower[section], airfoils_upper[section], 0.0005,  chord_normalized_pos)
    
# =============================================================================
#     Plot to see the distributions: uncomment if you want to see them
# =============================================================================
#    plt.figure(1)
#    plt.plot(radius_normalized_pos,chord_dist)
#    plt.figure(2)
#    plt.plot(radius_normalized_pos,twist_dist)
#    plt.figure(3)
#    plt.plot(radius_normalized_pos,quarter_chord_pos)
#    plt.figure(4)
#    plt.plot(radius_normalized_pos,anhedral_dist)
# =============================================================================
#   Interpolating the points to generate the mesh in the nondimensional unrotated
#   coordinates (x/c, y/R)       
# =============================================================================

    zero_index = np.where(chord_normalized_pos == 0)[0][0]
    chord_normalized_pos_lower = chord_normalized_pos[:zero_index]
    chord_normalized_pos_lower = chord_normalized_pos_lower[::-1]
    chord_normalized_pos_upper = chord_normalized_pos[zero_index:]
    
    points_ref_lower = (chord_normalized_pos_lower, radial_section_pos)
    points_ref_upper = (chord_normalized_pos_upper, radial_section_pos)
    
#    zeta_interp = np.linspace(-np.pi/2, np.pi/2, 2*number_points_chord+1)
#    chord_normalized_interp = (-np.cos(zeta_interp) + 1)
    zeta_interp = np.linspace(0, 2*np.pi, 2*number_points_chord+1)
    chord_normalized_interp = 0.5*(np.cos(zeta_interp) + 1)
    zero_index_interp = np.where(chord_normalized_interp == 0)[0][0]
    chord_lower_interp = chord_normalized_interp[:zero_index_interp]
    chord_lower_interp = np.flip(chord_lower_interp)
    chord_upper_interp = chord_normalized_interp[zero_index_interp:]
    
    
#    radius_interp = 1/np.log10(5)*np.log10(np.linspace(1,5, number_points_radial))
    zeta_radius = np.linspace(0,np.pi/2, number_points_radial)
    radius_interp = np.sin(zeta_radius)
#    index_threshhold = np.where(np.diff(radius_interp) < 0.02)[0]
#    if index_threshhold.size != 0:
#        radius_interp[index_threshhold[0]:] = np.arange(
#                radius_interp[index_threshhold[0]], radius_interp[-1], 0.02)
#    radius_interp = np.linspace(0, 1, number_points_radial)
    chord_lower_interp, radius_lower_interp = np.meshgrid(chord_lower_interp, radius_interp)
    chord_upper_interp, radius_upper_interp = np.meshgrid(chord_upper_interp, radius_interp)   
    
    lower_surf = np.flip(lower_surf, axis = 0)

    lower_surf_mesh = interpn(points_ref_lower, lower_surf,
                              (chord_lower_interp, radius_lower_interp))
    upper_surf_mesh = interpn(points_ref_upper, upper_surf, 
                              (chord_upper_interp, radius_upper_interp ))
    
# =============================================================================
#     Interpolating the curves
# =============================================================================
    chord_dist_interp = np.interp(radius_interp, radius_normalized_pos, chord_dist)
    twist_dist_interp = np.interp(radius_interp, radius_normalized_pos, twist_dist)
    quarter_chord_pos_interp = np.interp(radius_interp, radius_normalized_pos, quarter_chord_pos)
    anhedral_dist_interp = np.interp(radius_interp, radius_normalized_pos, anhedral_dist)
    
# =============================================================================
#   Application of transformations to the mesh, so represents the real mesh    
# =============================================================================
    
    chord_lower_mesh = chord_lower_interp.copy()
    chord_upper_mesh = chord_upper_interp.copy()
    
    for radial_index in range(number_points_radial):
        lower_surf_mesh[radial_index, :] = chord_dist_interp[radial_index]*lower_surf_mesh[radial_index,:]
        upper_surf_mesh[radial_index, :] = chord_dist_interp[radial_index]*upper_surf_mesh[radial_index,:]
        
        chord_lower_mesh[radial_index, :]= (chord_dist_interp[radial_index]*(chord_lower_interp[radial_index, :] - 1/4)
        + quarter_chord_pos_interp[radial_index]) 
        chord_upper_mesh[radial_index, :]= (chord_dist_interp[radial_index]*(chord_upper_interp[radial_index, :] - 1/4)
        + quarter_chord_pos_interp[radial_index])
    
    radius_upper_mesh = radius_upper_interp
    radius_lower_mesh = np.flip(radius_lower_interp, axis = 1)
    chord_lower_mesh = np.flip(chord_lower_mesh, axis = 1)
    lower_surf_mesh = np.flip(lower_surf_mesh, axis = 1)
    
    chord_mesh = np.concatenate((chord_lower_mesh, chord_upper_mesh), axis = 1)
    radius_mesh = np.concatenate((radius_lower_mesh, radius_upper_mesh), axis = 1)
    surf_mesh = np.concatenate((lower_surf_mesh, upper_surf_mesh), axis = 1)
    
    chord_mesh = np.reshape(chord_mesh, (1, chord_mesh.size))
    radius_mesh = np.reshape(radius_mesh, (1, radius_mesh.size))
    surf_mesh = np.reshape(surf_mesh, (1, surf_mesh.size))
    

    mesh_unrotated = np.row_stack((chord_mesh, radius_mesh, surf_mesh))
    
    mesh_with_twist = rotate_function(mesh_unrotated, twist_dist_interp, 'twist', 
                                      2*number_points_chord+1, quarter_chord_pos_interp)

    mesh_with_anhedral = rotate_function(mesh_with_twist, anhedral_dist_interp, 'anhedral',
                                2*number_points_chord+1)
    mesh_final = mesh_with_anhedral
    
#    mesh_final = correct_pitch_angle(mesh_final, twist_dist, radius_normalized_pos)
    
    mesh_final[1,:] = mesh_final[1,:]*total_radius + offset_radial
#    mesh_final[0,:] = mesh_final[0,:] + chord_dist[0]*1/4
#    mesh_final = connecting_te(mesh_final, 2*number_points_chord+1, len(radius_interp))
    
    mesh_final_grid_format = (np.reshape(mesh_final[0,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[1,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[2,:], (number_points_radial,2*number_points_chord+1)),)
    mesh_final = np.transpose(mesh_final)
    return mesh_final, mesh_final_grid_format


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
    
solidity = 0.084
radius = 2.1
offset_radial = 0.42
chord = (np.pi*(radius**2)*solidity)/(4*(radius))
mesh_params = {
       "chords" : [chord, chord],
       "sweeps" : [0, 0],
       "anhedral" : [0, 0],
       "airfoils_upper" : [[0.19686223,  0.47702609, -0.13478996,  0.70242524, 
                            -0.16258524, 0.45619176,  0.14372209, -0.10063132],
    
                           [0.19686223,  0.47702609, -0.13478996,  0.70242524, 
                            -0.16258524, 0.45619176,  0.14372209, -0.10063132],
                            
                           [ 0.17390889,  0.19507541,  0.13784468,  0.06941961,
                            0.28946327,-0.0445648 ,  0.32472266, -0.07867021],
                            
                           [ 0.17390889,  0.19507541,  0.13784468,  0.06941961,
                            0.28946327,-0.0445648 ,  0.32472266, -0.07867021]],
       "airfoils_lower" : [[-0.12307816, -0.011927  , -0.1832191 ,  0.07388046, 
                            -0.16568246,0.19901226, -0.44056924,  0.13391578,
                            -0.20942735, -0.05869374, -0.04224672],
                            
                           [-0.12307816, -0.011927  , -0.1832191 ,  0.07388046, 
                            -0.16568246,0.19901226, -0.44056924,  0.13391578,
                            -0.20942735, -0.05869374, -0.04224672],
                            
                           [-0.12692429,  0.03193788, -0.23701177,  0.10246665, 
                            -0.18590207, 0.26743394, -0.6414927 ,  0.44111789,
                            -0.46471667,  0.06036351, -0.0036544 ], 
                           [-0.12692429,  0.03193788, -0.23701177,  0.10246665, 
                            -0.18590207, 0.26743394, -0.6414927 ,  0.44111789,
                            -0.46471667,  0.06036351, -0.0036544 ]],
       "number_points_chord" : 40,
       "number_points_radial" : 50,
       "total_radius" : radius-offset_radial,
       "radial_section_pos" : [0, 0.6875, 0.875, 1],
       "offset_radial" : offset_radial
       }
twist_dist_first_reg = np.linspace(0,-4.57, int(300*(1.575-offset_radial)/(radius-offset_radial)))
twist_dist_secon_reg = np.linspace(-4.57,-3.55, int(300*(1.89-1.575)/(radius-offset_radial)))
twist_dist_third_reg = np.linspace(-3.55,-4.36, int(np.ceil(300*(radius-1.89)/(radius-offset_radial))))

twist_dist = np.concatenate((twist_dist_first_reg, twist_dist_secon_reg, twist_dist_third_reg))

mesh, mesh_grid = mesh_generator_mod(mesh_params, twist_dist)
ax = plt.figure().add_subplot(projection='3d')
ax.plot_wireframe(mesh_grid[0], mesh_grid[1], mesh_grid[2])
#ax.set_box_aspect([1.0, 1.0, 1.0])
#set_axes_equal(ax)