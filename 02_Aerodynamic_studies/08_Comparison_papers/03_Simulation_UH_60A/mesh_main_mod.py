import numpy as np
#from mesh_generator import mesh_generator
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
from scipy.interpolate import interpn
from auxiliary_functions import rotate_function,cst_airfoil, cst_spanwise_dist, connecting_te, correct_pitch_angle, anhedral_function,create_connectivity_matrix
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
    pass_test = True
    chord_control_points = params["chords"]
    quarter_pos_control_points = params["sweeps"]
    twist_control_points = params["twists"]
    anhedral_control_points = params["anhedral"]
    airfoils_upper = params["airfoils_upper"]
    airfoils_lower = params["airfoils_lower"]
    
    number_points_chord = params["number_points_chord"]
    number_points_radial = params["number_points_radial"]
    
    total_radius = params["total_radius"]
    
    radial_section_pos = params["radial_section_pos"]
    offset_radial = params["offset_radial"]
    pitch_angle = params["collective_pitch_angle"]*180/np.pi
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
    chord_dist = total_radius*cst_spanwise_dist(chord_control_points, radius_normalized_pos, N1, N2)
    twist_dist = -cst_spanwise_dist(twist_control_points, radius_normalized_pos, N1, N2)
    quarter_chord_pos = cst_spanwise_dist(quarter_pos_control_points, radius_normalized_pos, N1, N2)
#    quarter_chord_pos = np.concatenate(([0], quarter_chord_pos[1::]))
    
    anhedral_dist = total_radius*cst_spanwise_dist(anhedral_control_points, radius_normalized_pos, N1, N2)
    
    twist_dist = twist_dist*180/(np.pi)
    anhedral_dist = anhedral_dist*180/(np.pi)
    
    for section in range(len(radial_section_pos)):
        lower_surf[:,section], upper_surf[:,section]  = cst_airfoil(airfoils_lower[section], airfoils_upper[section], 0.000,  chord_normalized_pos)
#        zind = np.where(chord_normalized_pos == 0)[0][0]
#        plt.plot(chord_normalized_pos[zind:], upper_surf[:,section])
    
        diff_surfs = upper_surf[1:, section] - lower_surf[::-1, section]
##        print((diff_surfs<0).any)
        if (diff_surfs<0).any():
            pass_test = False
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
#    print(chord_normalized_pos_upper)
#    print( radial_section_pos)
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

    
    mesh_final_corrected_pitch = correct_pitch_angle(mesh_with_twist, twist_dist, radius_normalized_pos)
    
#    mesh_with_anhedral = anhedral_function(mesh_final_corrected_pitch, 2*number_points_chord+1, 
#                                           anhedral_dist_interp)
    mesh_with_anhedral = rotate_function(mesh_final_corrected_pitch, anhedral_dist_interp, 'anhedral',
                                2*number_points_chord+1)
    mesh_final = mesh_with_anhedral
    mesh_final[1,:] = mesh_final[1,:]*total_radius + offset_radial
#    mesh_final[0,:] = mesh_final[0,:] + chord_dist[0]*1/4
#    mesh_final = connecting_te(mesh_final, 2*number_points_chord+1, len(radius_interp))
    
    mesh_final_grid_format = (np.reshape(mesh_final[0,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[1,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[2,:], (number_points_radial,2*number_points_chord+1)),)
    mesh_final = np.transpose(mesh_final)
    return mesh_final, mesh_final_grid_format, pass_test

def mesh_generator_mod(params, sweep_dist):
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
    pass_test = True
    chord_control_points = params["chords"]
#    quarter_pos_control_points = params["sweeps"]
    twist_control_points = params["twists"]
    anhedral_control_points = params["anhedral"]
    airfoils_upper = params["airfoils_upper"]
    airfoils_lower = params["airfoils_lower"]
    
    number_points_chord = params["number_points_chord"]
    number_points_radial = params["number_points_radial"]
    total_radius = params["total_radius"]
    
    radial_section_pos = params["radial_section_pos"]
    offset_radial = params["offset_radial"]
#    pitch_angle = params["collective_pitch_angle"]*180/np.pi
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
    twist_dist = -cst_spanwise_dist(twist_control_points, radius_normalized_pos, N1, N2)
    quarter_chord_pos = sweep_dist
#    quarter_chord_pos = np.concatenate(([0], quarter_chord_pos[1::]))
    
    anhedral_dist = total_radius*cst_spanwise_dist(anhedral_control_points, radius_normalized_pos, N1, N2)
    
    twist_dist = twist_dist*180/(np.pi)
    anhedral_dist = anhedral_dist*180/(np.pi)
    
    for section in range(len(radial_section_pos)):
        lower_surf[:,section], upper_surf[:,section]  = cst_airfoil(airfoils_lower[section], airfoils_upper[section], 0.000,  chord_normalized_pos)
#        zind = np.where(chord_normalized_pos == 0)[0][0]
#        plt.plot(chord_normalized_pos[zind:], upper_surf[:,section])
    
        diff_surfs = upper_surf[1:, section] - lower_surf[::-1, section]
##        print((diff_surfs<0).any)
        if (diff_surfs<0).any():
            pass_test = False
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
#    print(chord_normalized_pos_upper)
#    print( radial_section_pos)
# =============================================================================
#     Interpolating the curves
# =============================================================================
    chord_dist_interp = np.interp(radius_interp, radius_normalized_pos, chord_dist)
    twist_dist_interp = np.interp(radius_interp, radius_normalized_pos, twist_dist)
    quarter_chord_pos_interp = quarter_chord_pos
#    quarter_chord_pos_interp = np.interp(radius_interp, radius_normalized_pos, quarter_chord_pos)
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

    
    mesh_final_corrected_pitch = correct_pitch_angle(mesh_with_twist, twist_dist, radius_normalized_pos)
    
#    mesh_with_anhedral = anhedral_function(mesh_final_corrected_pitch, 2*number_points_chord+1, 
#                                           anhedral_dist_interp)
    mesh_with_anhedral = rotate_function(mesh_final_corrected_pitch, anhedral_dist_interp, 'anhedral',
                                2*number_points_chord+1)
    mesh_final = mesh_with_anhedral
    mesh_final[1,:] = mesh_final[1,:]*total_radius + offset_radial
#    mesh_final[0,:] = mesh_final[0,:] + chord_dist[0]*1/4
#    mesh_final = connecting_te(mesh_final, 2*number_points_chord+1, len(radius_interp))
    
    mesh_final_grid_format = (np.reshape(mesh_final[0,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[1,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[2,:], (number_points_radial,2*number_points_chord+1)),)
    mesh_final = np.transpose(mesh_final)
    return mesh_final, mesh_final_grid_format, pass_test

def mesh_files(params, name_file, save_folder, sweep_dist):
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
    mesh_res, mesh_res_grid_format, pass_test = mesh_generator_mod(params, sweep_dist)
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

#mesh_params = {
#        "chords" : [0.2, 0.2, 0.2, 0.2],
##        "twists" : [0, 0.01, 0.03, 0.05],
#        "twists" : [0*3.14/180, 0*3.14/180, 0*3.14/180, 0*3.14/180],
#        "sweeps" : [0, 0.0, 0, 0],
#        "anhedral" : [0*3.14/180, 5*3.14/180, 10*3.14/180, 15*3.14/180],
#        "airfoils_upper" : [[0.05, 0.05, 0.05, 0.05], 
#                            [0.05, 0.05, 0.05, 0.05],
#                            [0.05, 0.05, 0.05, 0.05],
#                            [0.05, 0.05, 0.05, 0.05]],
#        "airfoils_lower" : [[-1, -1, -1, -1], 
#                            [-1, -1, -1, -1],
#                            [-1, -1, -1, -1],
#                            [-1, -1, -1, -1]],
#        "number_points_chord" : 20,
#        "number_points_radial" : 20,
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
##ax.plot_surface(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
##ax.scatter(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])
#ax.plot_wireframe(mesh_res_grid_format[0], mesh_res_grid_format[1], mesh_res_grid_format[2])

    
