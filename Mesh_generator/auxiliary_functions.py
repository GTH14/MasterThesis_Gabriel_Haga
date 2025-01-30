import numpy as np
from scipy.spatial.transform import Rotation as R

def sweep_function(chord_dist, quarter_pos):
# =============================================================================
#
#     Function applies sweep to define trailing and leading edge position
#     inputs:
#         chord_dist: list or numpy array
#             chord distribution alog the span
#         quarter_pos: list or numpy array
#             quarter position along the span
#     outpus:
#         coord_le: list or numpy array
#             position of the leading edge along the span
#         coord_te: list or numpy array
#             position of the trailing edge along the span
# =============================================================================
    pos_chordwise_te = quarter_pos - chord_dist*3/4
    return pos_chordwise_te 


def rotate_function(mesh_unrotated, angle_dist, type_rotation, number_points_per_section):
    dict_rotation = {"anhedral" : "x", "twist" : "y"}
    
    rotation_object = R.from_euler(dict_rotation[type_rotation], angle_dist, degrees = True)
    rotational_matrices = rotation_object.as_dcm()
    
    mesh_rotated = mesh_unrotated
    
    for index_rot in range(len(angle_dist)):
        
        mesh_rotated[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section]= np.matmul(
                rotational_matrices[index_rot], mesh_unrotated[:,index_rot*number_points_per_section:(index_rot+1)*number_points_per_section])
    return mesh_rotated
