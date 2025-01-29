import numpy as np
import scipy as sp
from cst_function_from_matlab import cst_airfoil, cst_spanwise_dist
def mesh_generator(params):
# =============================================================================
#     Function mesh generator:
# =============================================================================
# =============================================================================
#     Parameter definition part
# =============================================================================
    N1 = 0
    N2 = 0
    chord_control_points = params["chords"]
    twist_control_points = params["twists"]
    quarter_pos_control_points = params["sweeps"]
    anhedral_control_points = params["anhedral"]
    airfoils_upper = params["airfoils_upper"]
    airfoils_lower = params["airfoils_lower"]
    
    number_points_chord = params["number_points_chord"]
    number_points_span = params["number_points_span"]
    
# =============================================================================
#     Creating some auxiliary variables
# =============================================================================
    span_dist = np.linspace(0, 1, number_points_span)
    zeta = np.linspace(0, 2 * np.pi, number_points_chord + 1)
    chord_pos = 0.5 * (np.cos(zeta) + 1)
    
    lower_surf = np.ones((number_points_chord, len(airfoils_lower)))
    upper_surf = np.ones((number_points_chord, len(airfoils_upper)))
    
# =============================================================================
# Calculating the distributions and the airfoil shape
# =============================================================================
    chord_dist = cst_spanwise_dist(chord_control_points, span_dist, N1, N2)
    twist_dist = cst_spanwise_dist(twist_control_points, span_dist, N1, N2)
    quarter_chord_pos = cst_spanwise_dist(quarter_pos_control_points, span_dist, N1, N2)
    anhedral_dist = cst_spanwise_dist(anhedral_control_points, span_dist, N1, N2)
    
    for section in range(len(airfoils_upper)):
        lower_surf[:,section], upper_surf[:,section]  = cst_airfoil(
                airfoils_lower[section], airfoils_upper[section], 0, 
                chord_pos)
        
    ## Points for the interpolation
    
    
            
    return mesh_result
    pass

