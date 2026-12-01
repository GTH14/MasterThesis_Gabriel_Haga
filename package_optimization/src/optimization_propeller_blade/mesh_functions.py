import numpy as np
from scipy.special import comb
from scipy.spatial.transform import Rotation as R
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
from scipy.interpolate import interpn
from geomdl import BSpline

def rotate_function(mesh_unrotated, angle_dist, type_rotation, number_points_per_section,
                    *quarter_pos):

# =============================================================================
#     Rotate the mesh using the angle distribution (e.g. twist or anhedral)
#     
#     Parameters:
#     mesh_unrotated : list or numpy array
#         contains the position of the points from the mesh
#     angle_dist : list or numpy array
#         angle distribution along the radial direction
#     type_rotation : string or char
#         defines if it is a twist or anhedral rotation
#     number_points_per_section : int
#         number of points per section, which means the number of points that defines
#         the airfoil.
#     Optional: quarter_pos: list or numpy array
#         position of the quarter chord line along the span
#     Returns:
#     mesh_rotated : list or numpy array
#         mesh with the rotational transformation applied
# =============================================================================
# OBS.: Anhedral angles are not longer used, now the quarter position in the 
#    z-direction is now used. But it is still available to use.
    
    dict_rotation = {"anhedral" : "x", "twist" : "y"}
    
    rotation_object = R.from_euler(dict_rotation[type_rotation], np.asarray(angle_dist).reshape(-1, 1), degrees=True)
    rotational_matrices = rotation_object.as_matrix()
    
    mesh_rotated = mesh_unrotated.copy()
    if type_rotation == "twist":
#        add_term is used to move the quarter chord positions along the radius
#        to zero turning the quarter chord the rotation axis 
        add_term = quarter_pos[0]
        for index_rot in range(len(angle_dist)):
            mesh_rotated[0,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section] -= add_term[index_rot]
            mesh_rotated[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section]= np.matmul(
                    rotational_matrices[index_rot], mesh_rotated[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section])
            mesh_rotated[0,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section] += add_term[index_rot]
    else:
        for index_rot in range(len(angle_dist)):
            if index_rot == 0:
                continue
            else:
                add_term = mesh_rotated[1,(index_rot-1)*number_points_per_section:(index_rot)*number_points_per_section]
            mesh_rotated[0,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section] -= add_term
            
            mesh_rotated[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section]= np.matmul(
                    rotational_matrices[index_rot], mesh_rotated[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section])
            mesh_rotated[0,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section] += add_term
        
#        ax = plt.figure().add_subplot(projection='3d')
#        ax.scatter(mesh_rotated[0,:], mesh_rotated[1,:], mesh_rotated[2,:])
    return mesh_rotated

def twist_mod(mesh_unrotated, angle_dist, number_points_per_section):

# =============================================================================
#     Rotate the mesh using the angle distribution for 40 percent of chord(e.g. twist or anhedral)
#     
#     Parameters:
#     mesh_unrotated : list or numpy array
#         contains the position of the points from the mesh
#     angle_dist : list or numpy array
#         angle distribution along the radial direction
#     type_rotation : string or char
#         defines if it is a twist or anhedral rotation
#     number_points_per_section : int
#         number of points per section, which means the number of points that defines
#         the airfoil.
#     Returns:
#     mesh_with_twist : list or numpy array
#         mesh with the rotational transformation applied
# =============================================================================
# OBS.: Anhedral angles are not longer used, now the quarter position in the 
#    z-direction is now used. But it is still available to use.
    
    
    rotation_object = R.from_euler("y", np.asarray(angle_dist).reshape(-1, 1), degrees=True)
    rotational_matrices = rotation_object.as_matrix()
    
    mesh_with_twist = mesh_unrotated.copy()
#        add_term is used to move the quarter chord positions along the radius
#        to zero turning the quarter chord the rotation axis 
    for index_rot in range(len(angle_dist)):
        mesh_with_twist[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section]= np.matmul(
                rotational_matrices[index_rot], mesh_with_twist[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section])
    return mesh_with_twist

def cst_airfoil(weights_lower, weights_upper, te_thickness, chord_pos):

# =============================================================================
#     Create a set of airfoil coordinates using CST parametrization method.
#     
#     Parameters:
#     weights_lower : list or numpy array
#         CST weights of lower surface
#     weights_upper : list or numpy array
#         CST weights of upper surface
#     te_thickness : float
#         Trailing edge thickness
#     chord_pos : list or numpy array
#         Position chordwise of the calculated points
# 
#     Returns:
#     coord : numpy array
#         Set of x-y coordinates of airfoil generated by CST
# 
# =============================================================================
    # Create x coordinates

    # N1 and N2 parameters (N1 = 0.5 and N2 = 1 for airfoil shape)
    N1 = 0.5
    N2 = 1

    # Find the separation index between lower and upper surfaces
    zerind = np.where(chord_pos == 0)[0][0]
#
    chord_lower = chord_pos[:zerind]  # Lower surface x-coordinates
    chord_upper = chord_pos[zerind:]  # Upper surface x-coordinates
    
#    chord_lower = np.flip(chord_pos)
#    chord_upper = chord_pos
    # Call ClassShape function to determine surface y-coordinates
    y_lower = class_shape(weights_lower, chord_lower, N1, N2, te_thickness)
    y_upper = class_shape(weights_upper, chord_upper, N1, N2, te_thickness)

#    y = np.concatenate((y_lower, y_upper))  # Combine upper and lower y coordinates
#    coord = np.column_stack((chord_pos, y))  # Combine x and y into single output

    return y_lower, y_upper

def cst_spanwise_dist(weights, span_dist, N1, N2):
# =============================================================================
# 
#     Create a set of a parameters coordinates using CST parametrization method.
#     
#     Parameters:
#     weights : list or numpy array
#         CST weights
#     dz : float
#         Trailing edge thickness
#     number_points : int
#         Number of points to generate
# 
#     Returns:
#     coord : numpy array
#         Set of x-y coordinates of airfoil generated by CST
# 
# =============================================================================
    zeta = class_shape(weights, span_dist, N1, N2, 0)
#    coord = np.column_stack((span_dist, y))
    
    return zeta

def cubic_b_spline_spanwise_dist(control_points, span_dist):
# =============================================================================
# 
# =============================================================================
    b0 = control_points[0]
    b1 = control_points[1]
    b2 = control_points[2]
    b3 = control_points[3]
    C = lambda t: 1/6*((-b0 + 3*b1 - 3*b2 + b3)*t**3 + (3*b0 -6*b1 + 3*b2)*t**2
                       +(-3*b0 + 3*b1)*t +  (b0 + 4*b1 +b2)*np.ones(t.shape))
    curve = C(span_dist)
    return curve
def class_shape(w, x, N1, N2, dz):
# =============================================================================
# 
#     Compute the Class-Shape Function (CSF) y-coordinates.
# 
#     Parameters:
#     w : list or numpy array
#         CST weights for the shape function
#     x : numpy array
#         x-coordinates
#     N1 : float
#         Parameter for the Class function
#     N2 : float
#         Parameter for the Class function
#     dz : float
#         Trailing edge thickness
# 
#     Returns:
#     y : numpy array
#         y-coordinates computed using CST method
# 
# =============================================================================
    # Class function
    C = (x ** N1) * ((1 - x) ** N2)

    # Shape function using Bernstein Polynomials
    n = len(w) - 1  # Order of Bernstein polynomials

    # Compute Bernstein Polynomial Coefficients
    K = comb(n, np.arange(n + 1))

    # Shape function values
    S = np.zeros_like(x)
    for i in range(len(x)):
        for j in range(n + 1):
            S[i] += w[j] * K[j] * (x[i] ** j) * ((1 - x[i]) ** (n - j))

    # Compute final y output
    y = C * S + x * dz

    return y
def cst_thick_camber(weights_thick, weigths_camber, number_points_chords):
# =============================================================================
# 
#     Compute the Class-Shape Function (CSF) y-coordinates.
# 
#     Inputs:
#     weights_thick : list or numpy array
#         CST weights for the thickness distribution
#     weigths_camber : list or numpy array
#         CST weights for the camber distribution
#     number_points_chords : int
#         Number of points chordwise
# 
#     Outputs:
#     
# =============================================================================
    zeta = np.linspace(0, np.pi, number_points_chords)
    chord_dist = 1/2*(1 - np.cos(zeta))
#    print(chord_dist)
    N1 = 0.5
    N2 = 1
    
    N1_camber = 1
    N2_camber = 1
    camber_line = class_shape(weigths_camber, chord_dist,N1_camber, N2_camber, 0.0)
    thickness = class_shape(weights_thick, chord_dist, N1, N2, 0.0)
    
    return camber_line, thickness, chord_dist


def create_connectivity_matrix(number_points_chord, number_points_radial):
# =============================================================================
# 
#     Compute the Class-Shape Function (CSF) y-coordinates.
# 
#     Parameters:
#     w : list or numpy array
#         CST weights for the shape function
#     x : numpy array
#         x-coordinates
#     N1 : float
#         Parameter for the Class function
#     N2 : float
#         Parameter for the Class function
#     dz : float
#         Trailing edge thickness
# 
#     Returns:
#     y : numpy array
#         y-coordinates computed using CST method
# 
# =============================================================================
    number_points_per_sec = 2*number_points_chord + 1
    index_connectivity = -1
    connectivity_matrix = np.zeros(((number_points_radial-1)*(number_points_per_sec-1), 4))
    
    for index_section in range(1,number_points_radial):
        for index_point in range(1, number_points_per_sec):
            index_connectivity += 1
            connectivity_matrix[index_connectivity, :] = np.array([(index_section-1)*number_points_per_sec+index_point,
                               (index_section-1)*number_points_per_sec+index_point+1,
                               index_section*number_points_per_sec+index_point+1,
                               index_section*number_points_per_sec+index_point])
            
    return connectivity_matrix




def verify_te(mesh_res_grid_format):
    z_direction = mesh_res_grid_format[2]
    z_te_upper = z_direction[:,0]
    z_te_lower = z_direction[:,-1]
    
    te_thickness = z_te_lower - z_te_upper
#    radial_dir = np.linspace(0,1,len(te_thickness))
#    plt.figure(2)
#    plt.plot(radial_dir, te_thickness)
    
    return te_thickness


def dist_chord_for_airfoil(number_points_chord):
    
#    step_size_rad =  (3*np.pi/2-np.pi/2)/(number_points_chord+1)
    
    zeta_le = np.linspace(np.pi/2, 3*np.pi/2, number_points_chord+1)
    le = 0.5*(np.cos(zeta_le)+1)
    
    diff_le = np.diff(le)
    
    upper_te = np.linspace(0.5+diff_le[-1], 1 , 1/2*number_points_chord)
    lower_te = np.flip(np.linspace(0.5+diff_le[-1], 1 ,1/2*number_points_chord))
    
    chord_dist = np.concatenate((lower_te, le, upper_te))
    
    return chord_dist


def connecting_te(mesh_final, number_per_section, number_section):
    
    for section_index in range(number_section):
        mesh_final[:, number_per_section*(section_index+1)-1] = mesh_final[:, number_per_section*section_index]
    
    return mesh_final


def correct_pitch_angle(mesh, twist_dist, radial_dist, number_points_per_section,
                        num_sections, quarter_pos, *args):
# =============================================================================
#     Discover how many degrees of twist the 75% of the blade has and rotates
#    all the mesh to make it 0
# =============================================================================
    if len(args) == 0:
        root_angle = 0
    else:
        root_angle = args[0]
    index_75 = np.where(np.abs(radial_dist-0.75 ) == np.min(np.abs(radial_dist-0.75)))[0][0]
    twist_angle = twist_dist[index_75]+root_angle
    rotation_object = R.from_euler('y' , -twist_angle, degrees = True)
    rotation_matrix = rotation_object.as_matrix()
    mesh_final = mesh
    for index_rot in range(num_sections):
        mesh_final[0,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section] -= quarter_pos[index_rot]
        mesh_final[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section]= np.matmul(
                rotation_matrix, mesh_final[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section])
        mesh_final[0,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section] += quarter_pos[index_rot]
#    mesh_final = np.matmul(rotation_matrix, mesh)
    
    return mesh

def anhedral_function(mesh, number_per_section, anhedral_dist):
    for section_index in range(len(anhedral_dist)):
#        print(mesh[:,section_index*number_per_section:(section_index+1)*number_per_section])
        mesh[2,section_index*number_per_section:(section_index+1)*number_per_section] -= anhedral_dist[section_index]
    return mesh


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

def mesh_generator_airfoil_coeffs(params, pitch_angle=1):
# =============================================================================
#     Function mesh generator using upper and lower surface coeffs:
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
    twist_control_points = params["twists"]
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
    if params["type_radial_dist"] == "bspline":
        chord_dist = create_curve_bspline(chord_control_points, number_radial_generate)
        twist_dist = -create_curve_bspline(twist_control_points, number_radial_generate)
        quarter_chord_pos = create_curve_bspline(quarter_pos_control_points, number_radial_generate)
    elif params["type_radial_dist"] == "cst":
        chord_dist = cst_spanwise_dist(chord_control_points, radius_normalized_pos, N1, N2)
        twist_dist = -cst_spanwise_dist(twist_control_points, radius_normalized_pos, N1, N2)
        quarter_chord_pos = cst_spanwise_dist(quarter_pos_control_points, radius_normalized_pos, N1, N2)
#    quarter_chord_pos = np.concatenate(([0], quarter_chord_pos[1::]))
    
    anhedral_dist = total_radius*cst_spanwise_dist(anhedral_control_points, radius_normalized_pos, N1, N2)
    
    twist_dist = twist_dist*180/(np.pi)
#    anhedral_dist = anhedral_dist*180/(np.pi)
    
    for section in range(len(radial_section_pos)):
        lower_surf[:,section], upper_surf[:,section]  = cst_airfoil(airfoils_lower[section], airfoils_upper[section], 0.000,  chord_normalized_pos)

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
    

    mesh_unrotated = np.vstack((chord_mesh, radius_mesh, surf_mesh))
    
    mesh_with_twist = rotate_function(mesh_unrotated, twist_dist_interp, 'twist', 
                                      2*number_points_chord+1, quarter_chord_pos_interp)
#    mesh_with_anhedral = rotate_function(mesh_with_twist, anhedral_dist_interp, 'anhedral',
#                                2*number_points_chord+1)
    
    if pitch_angle == 0:
        mesh_final_corrected_pitch = correct_pitch_angle(mesh_with_twist, twist_dist, radius_normalized_pos,
                                                        2*number_points_chord+1, number_points_radial,
                                                        quarter_chord_pos_interp)
    else:
        mesh_final_corrected_pitch = correct_pitch_angle(mesh_with_twist, twist_dist, radius_normalized_pos,
                                                        2*number_points_chord+1, number_points_radial,
                                                        quarter_chord_pos_interp, pitch_angle)
    mesh_with_anhedral = anhedral_function(mesh_final_corrected_pitch, 2*number_points_chord+1, 
                                           anhedral_dist_interp)
    mesh_final = mesh_with_anhedral
    mesh_final[1,:] = mesh_final[1,:]*total_radius + offset_radial
#    mesh_final[0,:] = mesh_final[0,:] + chord_dist[0]*1/4
#    mesh_final = connecting_te(mesh_final, 2*number_points_chord+1, len(radius_interp))
    
    mesh_final_grid_format = (np.reshape(mesh_final[0,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[1,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[2,:], (number_points_radial,2*number_points_chord+1)),)
    mesh_final = np.transpose(mesh_final)
    return mesh_final, mesh_final_grid_format

def mesh_generator_thick_camber_coeffs(params,pitch_angle=1):
# =============================================================================
#     Function mesh generator using thick and camber to generate aifoils:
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
    twist_control_points = params["twists"]
    anhedral_control_points = params["anhedral"]
    
    thickness_weights = params["thickness"]
    camber_weights = params["camber"]
    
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
#    zeta = np.linspace(0, 2*np.pi, 2*number_chords_generate+1)
#    chord_normalized_pos = 0.5*(np.cos(zeta) + 1)
    
    lower_surf = np.ones((number_chords_generate, len(radial_section_pos)))
    upper_surf = np.ones((number_chords_generate +1,len(radial_section_pos)))
    
# =============================================================================
#   Calculating the distributions and the airfoil shape
# =============================================================================
    if params["type_radial_dist"] == "bspline":
#        print(chord_control_points)
        chord_dist = create_curve_bspline(chord_control_points, number_radial_generate)
        twist_dist = -create_curve_bspline(twist_control_points, number_radial_generate)
        quarter_chord_pos = create_curve_bspline(quarter_pos_control_points, number_radial_generate)
    elif params["type_radial_dist"] == "cst":
        chord_dist = cst_spanwise_dist(chord_control_points, radius_normalized_pos, N1, N2)
        twist_dist = -cst_spanwise_dist(twist_control_points, radius_normalized_pos, N1, N2)
        quarter_chord_pos = cst_spanwise_dist(quarter_pos_control_points, radius_normalized_pos, N1, N2)
#    quarter_chord_pos = np.concatenate(([0], quarter_chord_pos[1::]))
    
    anhedral_dist = cst_spanwise_dist(anhedral_control_points, radius_normalized_pos, N1, N2)
    
    twist_dist = twist_dist*180/(np.pi)
#    anhedral_dist = anhedral_dist*180/(np.pi)
    
    for section in range(len(radial_section_pos)):
        camber_line, thickness, chord_pos_normalized   = cst_thick_camber(thickness_weights[section], camber_weights[section], number_chords_generate+1)
        lower_surf[:,section] = camber_line[1:] - thickness[1:]/2
        upper_surf[:,section] = camber_line + thickness/2
#        plt.figure(1)
#        plt.plot(chord_pos_normalized[1:], lower_surf[:,section])
#        plt.plot(chord_pos_normalized, upper_surf[:,section])
    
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
    
    points_ref_lower = (chord_pos_normalized[1:], radial_section_pos)
    points_ref_upper = (chord_pos_normalized, radial_section_pos)
    
    zeta_interp = np.linspace(0, 2*np.pi, 2*number_points_chord+1)
    chord_normalized_interp = 0.5*(np.cos(zeta_interp) + 1)
    zero_index_interp = np.where(chord_normalized_interp == 0)[0][0]
    
    chord_lower_interp = chord_normalized_interp[:zero_index_interp]
    chord_lower_interp = np.flip(chord_lower_interp)
    chord_upper_interp = chord_normalized_interp[zero_index_interp:]
#    radius_interp = 1/np.log10(5)*np.log10(np.linspace(1,5, number_points_radial))
    zeta_radius = np.linspace(0,np.pi/2, number_points_radial)
    radius_interp = np.sin(zeta_radius)

    chord_lower_interp, radius_lower_interp = np.meshgrid(chord_lower_interp, radius_interp)
    chord_upper_interp, radius_upper_interp = np.meshgrid(chord_upper_interp, radius_interp)   

    lower_surf_mesh = interpn(points_ref_lower, lower_surf,
                              (chord_lower_interp, radius_lower_interp))
    upper_surf_mesh = interpn(points_ref_upper, upper_surf, 
                              (chord_upper_interp, radius_upper_interp))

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
    

    mesh_unrotated = np.vstack((chord_mesh, radius_mesh, surf_mesh))

    mesh_with_twist = rotate_function(mesh_unrotated, twist_dist_interp, 'twist', 
                                      2*number_points_chord+1, quarter_chord_pos_interp)

    if pitch_angle == 0:
        mesh_final_corrected_pitch = correct_pitch_angle(mesh_with_twist, twist_dist, radius_normalized_pos,
                                                        2*number_points_chord+1, number_points_radial,
                                                        quarter_chord_pos_interp)
    else:
        mesh_final_corrected_pitch = correct_pitch_angle(mesh_with_twist, twist_dist, radius_normalized_pos,
                                                        2*number_points_chord+1, number_points_radial,
                                                        quarter_chord_pos_interp, pitch_angle)
    
    mesh_with_anhedral = anhedral_function(mesh_final_corrected_pitch, 2*number_points_chord+1, 
                                           anhedral_dist_interp)
#    mesh_with_anhedral = rotate_function(mesh_final_corrected_pitch, anhedral_dist_interp, 'anhedral',
#                                2*number_points_chord+1)
    mesh_final = mesh_with_anhedral
    mesh_final[1,:] = mesh_final[1,:]*total_radius + offset_radial
#    mesh_final[0,:] = mesh_final[0,:] + chord_dist[0]*1/4
#    mesh_final = connecting_te(mesh_final, 2*number_points_chord+1, len(radius_interp))
    
    mesh_final_grid_format = (np.reshape(mesh_final[0,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[1,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[2,:], (number_points_radial,2*number_points_chord+1)),)
    mesh_final = np.transpose(mesh_final)
    return mesh_final, mesh_final_grid_format

def mesh_generator_airfoil_coeffs_mod_prop(params):
# =============================================================================
#     Function mesh generator using upper and lower surface coeffs:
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
    twist_control_points = params["twists"]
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
    twist_dist = -cst_spanwise_dist(twist_control_points, radius_normalized_pos, N1, N2)
    quarter_chord_pos = cst_spanwise_dist(quarter_pos_control_points, radius_normalized_pos, N1, N2)
#    quarter_chord_pos = np.concatenate(([0], quarter_chord_pos[1::]))
    
    anhedral_dist = total_radius*cst_spanwise_dist(anhedral_control_points, radius_normalized_pos, N1, N2)
    
    twist_dist = twist_dist*180/(np.pi)
#    anhedral_dist = anhedral_dist*180/(np.pi)
    
    for section in range(len(radial_section_pos)):
        lower_surf[:,section], upper_surf[:,section]  = cst_airfoil(airfoils_lower[section], airfoils_upper[section], 0.00614/2,  chord_normalized_pos)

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
        
        
        chord_lower_mesh[radial_index, :]= (chord_dist_interp[radial_index]*(chord_lower_interp[radial_index, :] - 0.4)
        + quarter_chord_pos_interp[radial_index]) 
        chord_upper_mesh[radial_index, :]= (chord_dist_interp[radial_index]*(chord_upper_interp[radial_index, :] - 0.4)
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
    

    mesh_unrotated = np.vstack((chord_mesh, radius_mesh, surf_mesh))
    
    mesh_with_twist = twist_mod(mesh_unrotated, twist_dist_interp,  2*number_points_chord+1)
#    mesh_with_anhedral = rotate_function(mesh_with_twist, anhedral_dist_interp, 'anhedral',
#                                2*number_points_chord+1)
    
#    mesh_final_corrected_pitch = correct_pitch_angle(mesh_with_twist, twist_dist, radius_normalized_pos,
#                                                      2*number_points_chord+1, number_points_radial,
#                                                      quarter_chord_pos_interp)
    mesh_final_corrected_pitch = mesh_with_twist
    mesh_with_anhedral = anhedral_function(mesh_final_corrected_pitch, 2*number_points_chord+1, 
                                           anhedral_dist_interp)
    mesh_final = mesh_with_anhedral
    mesh_final[1,:] = mesh_final[1,:]*total_radius + offset_radial
#    mesh_final[0,:] = mesh_final[0,:] + chord_dist[0]*1/4
#    mesh_final = connecting_te(mesh_final, 2*number_points_chord+1, len(radius_interp))
    
    mesh_final_grid_format = (np.reshape(mesh_final[0,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[1,:], (number_points_radial,2*number_points_chord+1)),
                              np.reshape(mesh_final[2,:], (number_points_radial,2*number_points_chord+1)),)
    mesh_final = np.transpose(mesh_final)
    return mesh_final, mesh_final_grid_format

def mesh_files_thick_camber_coeffs(params, name_file, save_folder, pitch_angle=0):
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
    mesh_res, mesh_res_grid_format = mesh_generator_thick_camber_coeffs(params, pitch_angle=pitch_angle)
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
    return mesh_res, mesh_res_grid_format, connectivty_matrix

def mesh_files_airfoil_coeffs(params, name_file, save_folder, pitch_angle=0):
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
    mesh_res, mesh_res_grid_format = mesh_generator_airfoil_coeffs(params,pitch_angle=pitch_angle)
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
    return mesh_res, mesh_res_grid_format, connectivty_matrix


def create_curve_bspline(ctrl_points, num_radial, p=3):
#    print(ctrl_points)
    num_ctrl_points = len(ctrl_points)
    curve = BSpline.Curve()
    curve.degree = p
    pos_radial = np.linspace(0, 1, num_ctrl_points)
    m = num_ctrl_points + p 
    curve.ctrlpts = np.column_stack((pos_radial, ctrl_points)).tolist()
    
    knots_mid = np.linspace(0, 1, m - 2 * p + 1)
    # print(knots_mid)
    knots = np.concatenate((np.zeros(p), knots_mid, np.ones(p)))
    curve.knotvector = knots
    
    curve.delta = 1/(num_radial)
    
    curve_points = np.array(curve.evalpts)
    return curve_points[:, 1]

    
if __name__ == "__main__":
#    weights_camber = np.array([0.1, 0.2, 0.5, 0.2, 0.1])
#    weights_thickness = np.array([0.5, 0.2, 0.1])
#    
#    num_chord = 300
#    
#    camber_line, thickness, chord_dist = cst_thick_camber(weights_thickness,weights_camber, num_chord)
#    
#    theta = np.arctan(np.diff(camber_line)/np.diff(chord_dist))root_chord
#    
#    chord_upper = chord_dist[1:] - np.multiply(thickness[1:]/2, np.sin(theta))
#    surf_upper = camber_line[1:] + np.multiply(thickness[1:]/2, np.cos(theta))
#    chord_control_points
#    chord_lower = chord_dist[1:] + np.multiply(thickness[1:]/2, np.sin(theta))
#    surf_lower = camber_line[1:] - np.multiply(thickness[1:]/2, np.cos(theta))
#    
#    chord_lower = np.concatenate(([0], chord_lower))
#    chord_upper = np.concatenate(([0], chord_upper))
#    
#    surf_lower = np.concatenate(([0], surf_lower))
#    surf_upper = np.concatenate(([0], surf_upper))
#    
#    surf_upper_mod = camber_line + thickness/2
#    surf_lower_mod = camber_line - thickness/2
#    
#    radius = weights_thickness[0]**2/8
#    x_radius = radius*np.cos(theta[0])-radius*np.cos(np.linspace(0,2*np.pi, 300))
#    y_radius = radius*np.sin(np.linspace(0,2*np.pi, 300))+radius*np.sin(theta[0])
#    plt.figure(1)
##    ax = plt.Axes(1)
#    plt.plot(chord_upper, surf_upper)
#    plt.plot(chord_lower, surf_lower)
#    
#    plt.plot(chord_dist, surf_lower_mod)chord_control_points
#    plt.plot(chord_dist, surf_upper_mod)
#    plt.plot(chord_dist, camber_line)
#    plt.axis('equal')
#    for index in range(len(chord_upper)):
#        plt.plot([chord_lower[index], chord_upper[index]], [surf_lower[index], surf_upper[index]], color='r')
#    plt.plot(chord_dist, thickness)
#    plt.plot(x_radius, y_radius)

#    plt.figure(2)
#    plt.plot(chord_dist[:-1], theta*180/np.pi)
#    plt.show()
#    zeta = np.linspace(0, np.pi/2, 300)
#    span_dist = np.sin(zeta)
#    control_points = np.array([0.2, 0.3, 0.2, 0.3   ])
#    curve = cst_spanwise_dist(control_points, span_dist, 0, 0)
#    plt.figure(1)
#    plt.plot(span_dist, curve)
#    plt.show()
    # Create a 3-dimensional B-spline Curve
    # Create a 3-dimensional B-spline Curve
    
# =============================================================================
#     Varibles control
# =============================================================================
    root_chord = 0.5
    tip_chord = 0.2
# =============================================================================
#     
# =============================================================================
    curve = BSpline.Curve()
    
    # Set degree
    curve.degree = 3
    pos_radial = np.linspace(0, 1, 5)
    weights = [0.4, 0.20343126, 0.11705792, 0.30743786, 0.05]
    
    curve_func = create_curve_bspline(weights, 300)
    
    # Set control points
    curve.ctrlpts = np.column_stack((pos_radial, weights)).tolist()
    
    # Set knot vector
    knots_mid = np.linspace(0, 1, len(weights)+4 - 6)
    knots = np.concatenate(([0, 0, 0], knots_mid, [1, 1, 1]))
    curve.knotvector = knots
    # Set evaluation delta (controls the number of curve points)
    curve.delta = 1/300
    
    # Get curve points (the curve will be automatically evaluated)
    curve_points = np.array(curve.evalpts)
    print(curve_func)
    der = lambda x: curve.derivatives(u = x, order=1)
    ctrlpts = np.array(curve.ctrlpts)
#    ax = plt.figure().add_subplot(projection='3d')
    plt.plot(curve_points[:,0], curve_points[:, 1])
    plt.plot(curve_points[:,0], curve_func)
    plt.scatter(ctrlpts[:, 0], ctrlpts[:, 1])
    
    plt.show()
