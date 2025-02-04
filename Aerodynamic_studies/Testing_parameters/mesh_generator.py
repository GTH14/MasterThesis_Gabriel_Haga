import numpy as np
from scipy.interpolate import interpn
from auxiliary_functions import rotate_function,cst_airfoil, cst_spanwise_dist, dist_chord_for_airfoil
from matplotlib import pyplot as plt

def mesh_generator(params):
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
    twist_control_points = params["twists"]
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
    
#    radius_normalized_pos = np.log10(np.linspace(1, 10, number_points_radial))
    radius_normalized_pos = np.linspace(0, 1, number_points_radial)
    zeta = np.linspace(-np.pi/2, np.pi/2, 2*number_points_chord+1)
    chord_normalized_pos = (-np.cos(zeta) + 1)
    
    lower_surf = np.ones((number_points_chord, len(radial_section_pos)))
    upper_surf = np.ones((number_points_chord +1,len(radial_section_pos)))
    
# =============================================================================
# Calculating the distributions and the airfoil shape
# =============================================================================
    chord_dist = cst_spanwise_dist(chord_control_points, radius_normalized_pos, N1, N2)
    twist_dist = -cst_spanwise_dist(twist_control_points, radius_normalized_pos, N1, N2)
    quarter_chord_pos = cst_spanwise_dist(quarter_pos_control_points, radius_normalized_pos, N1, N2)
#    quarter_chord_pos = np.concatenate(([0], quarter_chord_pos[1::]))
    
    anhedral_dist = cst_spanwise_dist(anhedral_control_points, radius_normalized_pos, N1, N2)
    
    twist_dist = twist_dist*180/(np.pi)
    anhedral_dist = anhedral_dist*180/(np.pi)
    
    for section in range(len(radial_section_pos)):
        lower_surf[:,section], upper_surf[:,section]  = cst_airfoil(airfoils_lower[section], airfoils_upper[section], 0.0001,  chord_normalized_pos)
    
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
# Interpolating the points to generate the mesh in the nondimensional unrotated
# coordinates (x/c, y/R)       
# =============================================================================
    zero_index = np.where(chord_normalized_pos == 0)[0][0]
    chord_normalized_pos_lower = chord_normalized_pos[:zero_index]
    chord_normalized_pos_lower = chord_normalized_pos_lower[::-1]
    chord_normalized_pos_upper = chord_normalized_pos[zero_index:]
    
    points_ref_lower = (chord_normalized_pos_lower, radial_section_pos)
    points_ref_upper = (chord_normalized_pos_upper, radial_section_pos)
    
    chord_lower_interp = chord_normalized_pos_lower
    chord_upper_interp = chord_normalized_pos_upper
    
#    chord_lower_interp = np.linspace(np.min(chord_normalized_pos_lower),1, number_points_chord)
#    
#    chord_upper_interp = 0.5*(np.cos(np.linspace(np.pi, 2 * np.pi,number_points_chord+1))+1)
    
#    chord_interp = dist_chord_for_airfoil(number_points_chord)
#    zero_index_interp = np.where(chord_interp == 0)[0][0]
#    
#    chord_lower_interp = chord_interp[:zero_index_interp]
#    chord_lower_interp = chord_lower_interp[::-1]
    
#    chord_upper_interp = chord_interp[zero_index_interp:]
    
#    radius_interp = np.log10(np.linspace(1, 10, number_points_radial))
    
    radius_interp = 1/np.log10(1.8)*np.log10(np.linspace(1,1.8, number_points_radial))
    
    
#    radius_interp = np.linspace(0, 1, number_points_radial)
    chord_lower_interp, radius_lower_interp = np.meshgrid(chord_lower_interp, radius_interp)
    chord_upper_interp, radius_upper_interp = np.meshgrid(chord_upper_interp, radius_interp)   
    
    lower_surf = np.flip(lower_surf, axis = 0)
#    chord_lower_interp = np.reshape(chord_lower_interp, (chord_lower_interp.size, 1))
#    radius_interp_lower = np.reshape(radius_interp_lower, (radius_interp_lower.size,1))
#    
#    chord_upper_interp = np.reshape(chord_upper_interp, (chord_upper_interp.size, 1))
#    radius_interp_upper = np.reshape(radius_interp_upper, (radius_interp_upper.size,1))
#    
#    points_interp_lower = np.column_stack((chord_lower_interp, radius_interp_lower))
#    points_interp_upper = np.column_stack((chord_upper_interp, radius_interp_upper))
    
    lower_surf_mesh = interpn(points_ref_lower, lower_surf, (chord_lower_interp, radius_lower_interp))
    upper_surf_mesh = interpn(points_ref_upper, upper_surf, (chord_upper_interp, radius_upper_interp ))
# =============================================================================
# Application of transformations to the mesh, so represents the real mesh    
# =============================================================================
    
    chord_lower_mesh = chord_lower_interp.copy()
    chord_upper_mesh = chord_upper_interp.copy()
    
    for radial_index in range(number_points_radial):
        lower_surf_mesh[radial_index, :] = chord_dist[radial_index]*lower_surf_mesh[radial_index,:]
        upper_surf_mesh[radial_index, :] = chord_dist[radial_index]*upper_surf_mesh[radial_index,:]
        
        chord_lower_mesh[radial_index, :]= chord_dist[radial_index]*(chord_lower_interp[radial_index, :] - 1/4) + quarter_chord_pos[radial_index] 
        chord_upper_mesh[radial_index, :]= chord_dist[radial_index]*(chord_upper_interp[radial_index, :] - 1/4) + quarter_chord_pos[radial_index]
    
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
    
    mesh_with_twist = rotate_function(mesh_unrotated, twist_dist, 'twist', 
                                      2*number_points_chord+1, quarter_chord_pos)
    
    mesh_with_anhedral = rotate_function(mesh_with_twist, anhedral_dist, 'anhedral',
                                2*number_points_chord+1)
    mesh_final = mesh_with_anhedral
    mesh_final[1,:] = mesh_final[1,:]*total_radius + offset_radial
#    mesh_final[0,:] = mesh_final[0,:] + chord_dist[0]*1/4
    
    mesh_final_grid_format = (np.reshape(mesh_final[0,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[1,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[2,:], (number_points_radial,2*number_points_chord+1)),)
    mesh_final = np.transpose(mesh_final)
    return mesh_final, mesh_final_grid_format

