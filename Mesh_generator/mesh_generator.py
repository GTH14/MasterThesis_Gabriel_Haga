import numpy as np
import scipy as sp
from cst_function_from_matlab import cst_airfoil, cst_spawise_dist
def mesh_generator(params):
    chord_control_points = params["chords"]
    twist_control_points = params["twists"]
    quarter_pos_control_points = params["sweeps"]
    anhedral_control_points = params["anhedral"]
    airfoils_upper = params["airfoils_upper"]
    airfoils_lower = params["airfoils_lower"]
    
    number_points_chord = params["number_points_chord"]
    number_points_span = params["number_points_span"]
    
    
    airfoil_coordinates = dict.fromkeys(np.arange(len(airfoils_upper)))
    for section in range(len(airfoils_upper)):
        airfoil_coordinates[section] = cst_airfoil(
                airfoils_lower[section], airfoils_upper[section], 0, 
                number_points_chord)
        
    
            
    return mesh_result
    pass

