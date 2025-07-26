from scipy.spatial.transform import Rotation as R
import numpy as np
import os

from optimization_propeller_blade import plot_functions as pf
from optimization_propeller_blade import analysis_functions as afun
user_defined = {
        # Geometric parameters
        "total_radius" : 2.1,
        "offset_radial" : 0.2,
        "number_points_chord" : 20,
        "number_points_radial" : 13,
        "radial_section_pos" : [0, 0.5, 1],
        "number_optimal_designs" : 10,
        "root_chord" : 0.4, # [m]
        "curve_fit_method" : "bspline",
        }

# # Optimal result no anhedral
# mesh_params = {
#         "chords" : [0.4, 0.21142603, 0.69409892, 0.68200418, 0.05],
# #        "twists" : [0, 0.01, 0.03, 0.05],
#         "twists" :[0.21453735, 0.11353276, 0.26343332, 0.08492114],
#         "sweeps" : [ 0., 0.07298361, 0.26715559,  0.39674654, -0.09954739],
#         "anhedral" : [0, 0.0, 0.0, 0.0],
#         "camber" : [[0.06616337, 0.00984301, 0.10060965],
#                     [0.00614184, 0.59237399, 0.42226893],
#                     [0.39632797, 0.31016978, 0.49270947]],
                
#         "thickness" : [[0.52800148, 0.53254502, 0.09105901],
#                         [0.51649643, 0.77523316, 0.05343015],
#                         [0.85244754, 0.84668791, 0.18442874]],
                      
#         "number_points_chord" : user_defined["number_points_chord"],
#         "number_points_radial" : user_defined["number_points_radial"],
#         "total_radius" : user_defined["total_radius"],
#         "radial_section_pos" : user_defined["radial_section_pos"],
#         "offset_radial" : user_defined["offset_radial"],
#         "type_radial_dist": user_defined["curve_fit_method"]
#         }







save_var_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/vars"
# afun.save_vars(save_var_folder, "mesh_params")
afun.load_vars(save_var_folder)

save_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/Images/geom_plots"
if not(os.path.isdir(save_folder)):
    os.mkdir(save_folder)

want_show = False
# meshfig_name = "Test.pdf"
# meshfig_name = os.path.join(save_folder, meshfig_name)
# pf.plot_mesh_thick_camber_coeffs(mesh_params, 12, 12, meshfig_name)

rad_dist_name = "distribution_"
rad_dist_name = os.path.join(save_folder, rad_dist_name)
pf.plot_radial_distributions(mesh_params, rad_dist_name, width=8, height=6)

# airfoil_name = "Test.pdf"
# airfoil_name = os.path.join(save_folder, airfoil_name)
# pf.plot_airfoils_sec(mesh_params, airfoil_name, width=8, height=6, show = want_show)