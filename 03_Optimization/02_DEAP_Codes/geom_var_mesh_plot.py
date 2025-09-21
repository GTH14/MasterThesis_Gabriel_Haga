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

# Optimal result anhedral
# mesh_params = {
#         "chords" : [0.4, 0.21142603, 0.62200994, 0.68200418, 0.05],
# #        "twists" : [0, 0.01, 0.03, 0.05],
#         "twists" :[0.21453735, 0.11353276, 0.26343332, 0.03326],
#         "sweeps" :[0., -0.12322622, 0.23714242, 0.33420321, -0.36863272],
#         "anhedral" : [ 0., -0.06014311, -0.00896921, -0.19176416, -0.10669109],
#         "camber" :[[0.06616337, 0.01137942, 0.16060023],
#                    [0.04187802, 0.58732703, 0.39288279],
#                    [0.39632797, 0.39959028, 0.49270947]],
                
#         "thickness" : [[0.52800148, 0.48438062, 0.09105901],
#                        [0.51649643, 0.73150217, 0.13975435],
#                        [0.90253315, 0.49553675, 0.19893664]],                      
#         "number_points_chord" : user_defined["number_points_chord"],
#         "number_points_radial" : user_defined["number_points_radial"],
#         "total_radius" : user_defined["total_radius"],
#         "radial_section_pos" : user_defined["radial_section_pos"],
#         "offset_radial" : user_defined["offset_radial"],
#         "type_radial_dist": user_defined["curve_fit_method"]
#         }
mesh_params1 = {
        "chords" : [0.4, 0.21142603, 0.62200994, 0.68200418, 0.05],
#        "twists" : [0, 0.01, 0.03, 0.05],
        "twists" :[0.21453735, 0.11353276, 0.26343332, 0.03326],
        "sweeps" :[0., -0.12322622, 0.23714242, 0.33420321, -0.36863272],
        "anhedral" : [ 0., -0.06014311, -0.00896921, -0.19176416, -0.10669109],
        "camber" :[[0.14036107, 0.1085954, 0.40359582],
                   [0.02758921, 0.30795039, 0.4176893],
                   [0.04431619, 0.32750986, 0.29956711]],
                
        "thickness" : [[0.73629385, 0.42755205, 0.31616506],
                       [0.67940052, 0.79502162, 0.13286292],
                       [0.60989234, 0.78300304, 0.44449394]],                      
        "number_points_chord" : user_defined["number_points_chord"],
        "number_points_radial" : user_defined["number_points_radial"],
        "total_radius" : user_defined["total_radius"],
        "radial_section_pos" : user_defined["radial_section_pos"],
        "offset_radial" : user_defined["offset_radial"],
        "type_radial_dist": user_defined["curve_fit_method"]
        }

# save0_var_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/vars_folder/vars_00"
# afun.load_vars(save0_var_folder)
# save1_var_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/vars_folder/vars_01"
# afun.load_vars(save1_var_folder)
# save2_var_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/vars_folder/vars_02"
# afun.load_vars(save2_var_folder)
# save3_var_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/vars_folder/vars_03"
# afun.load_vars(save3_var_folder)
# save4_var_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/vars_folder/vars_04"
# afun.load_vars(save4_var_folder)

save1_var_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/vars"
# afun.save_vars(save_var_folder, "mesh_params")
afun.load_vars(save1_var_folder)

save_folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/geom_plots"
if not(os.path.isdir(save_folder)):
    os.mkdir(save_folder)

want_show = True
# meshfig_name = "Test.pdf"
# meshfig_name = os.path.join(save_folder, meshfig_name)
# pf.plot_mesh_thick_camber_coeffs(mesh_params, 12, 12, meshfig_name)

# rad_dist_name = "comparison_multi_"
# rad_dist_name = os.path.join(save_folder, rad_dist_name)
# pf.plot_radial_distributions_multi([mesh_params_01, mesh_params_02, mesh_params_03], rad_dist_name, 
#                                    labels=["Individual 1","Individual 2", "Individual 3"], width=8, height=6)

airfoil_name = "comparison_worst_optimal_.pdf"
airfoil_name = os.path.join(save_folder, airfoil_name)
pf.plot_airfoils_sec_multi_separate_figs([mesh_params_no_anhedral, mesh_params1], airfoil_name,
                                          labels=["Optimal","Worst"],
                                          width=8, height=6, show = want_show)