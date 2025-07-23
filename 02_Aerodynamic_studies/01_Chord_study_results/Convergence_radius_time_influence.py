import optimization_propeller_blade.analysis_functions as afun
import optimization_propeller_blade.interface_functions as interf
import optimization_propeller_blade.mesh_functions as mfun
from optimization_propeller_blade.dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, dict_geo

import time
from scipy.spatial.transform import Rotation as R
import matplotlib.pyplot as plt
import os
import subprocess
import numpy as np
user_defined = {
        
        # Simulation parameters
        "comp_name" : "blade",
        "file_name" : "blade_input.h5",
        "u_inf" : "(/57, 0, 0/)",
        "P_inf" : "101325.0",
        "a_inf" : "340.0",
        "mu_inf" : "0.000018",
        "rho_inf" : "1.225",
        "rot_rate" : 62, # [rad/s]
        "inclination" : -5, # [deg]
        "n_blades" : 2, 
        "angle_step" : 5, # [deg]
        "n_rotations" : 4, # number of rotations
        "loads_dat_file_name" : "dat_loads",
        "reference_tag" : "rotor",
        "box_length_x" : 3, # Normalized by the radius
        "box_length_y" : 3, # Normalized by the radius
        "box_length_z" : 3, # Normalized by the radius
        "rotations_remove" : 3,
        "remove_data_end_index" : 10,
        "curve_fit_method" : "bspline",
        
        # Geometric parameters
        "total_radius" : 2.,
        "offset_radial" : 0.2,
        "number_points_chord" : 20,
        "number_points_radial" : 13,
        "radial_section_pos" : [0, 0.5, 1],
        "number_optimal_designs" : 10,
        "root_chord" : 0.4, # [m]
        }

def update_user_defined():
# =============================================================================
#     Calculates parameters dependents from other user defined parametes and
#    updates the user defined dictionary
# =============================================================================
    global user_defined
    time_step = user_defined["angle_step"]*np.pi / (user_defined["rot_rate"] * 180)
    number_steps = int(360 * user_defined["n_rotations"] / user_defined["angle_step"]) + 1
    time_end = 360 * time_step * user_defined["n_rotations"] / user_defined["angle_step"]
    remove_data_start_index = 360*user_defined["rotations_remove"]/user_defined["angle_step"]
    
    rot_matrix = R.from_euler("y", user_defined["inclination"], degrees = True)
    rot_matrix = rot_matrix.as_matrix()
    rot_axis = np.matmul(rot_matrix, np.array([0, 0, 1]))
    rot_axis = "(/" + str(rot_axis.tolist())[1:-2] + "/)"
    
    radius = user_defined["total_radius"]
    box_length_x = user_defined["box_length_x"]
    box_length_y = user_defined["box_length_y"]
    box_length_z = user_defined["box_length_z"]
    box_min = [-radius*box_length_x, -radius*box_length_y,-radius*box_length_z]
    box_max = [radius*box_length_x, radius*box_length_y,radius*box_length_z]
    
    user_defined["remove_data_start_index"] = int(remove_data_start_index)
    user_defined["dt"] = time_step
    user_defined["dt_out"] = time_step
    user_defined["tend"] = time_end
    user_defined["end_res"] = number_steps
    user_defined["rot_axis"] = rot_axis
    user_defined["particles_box_min"] = "(/"+str(box_min)[1:-1]+"/)"
    user_defined["particles_box_max"] = "(/"+str(box_max)[1:-1]+"/)"
    
    rho = float(user_defined["rho_inf"])
    radius = user_defined["total_radius"]+user_defined["offset_radial"]
    rot_rate = user_defined["rot_rate"]
    
#    user_defined["power_coeff_denominator"] = (1/2*rho*np.pi*radius**5*rot_rate**3)
    user_defined["thrust_coeff_denominator"] = (1/2*rho*np.pi*radius**4*rot_rate**2)
update_user_defined()
all_dict = {"pre": dict_pre, 
            "solver" : dict_solver, 
            "post" : dict_post,
            "geom" : dict_geo,
            "ref" : dict_reference
            }
dict_types = ["pre", "solver", "post", "geom", "ref"]

solver_path = ""
for dict_type in dict_types:
    modified_dict = all_dict[dict_type]
    if dict_type == "ref":
        for opt in user_defined:
            if opt in modified_dict:
                modified_dict[opt] = str(user_defined[opt])
        continue
    for header in modified_dict:
        for opt in user_defined:
            if opt in modified_dict[header]:
                modified_dict[header][opt] = str(user_defined[opt])
    all_dict[dict_type] = modified_dict

times = []
save_folder = "/scratch/ge92sos/Results/02_Aerodynamic_studies/02_Convergence"
for num_radial in [10,12,15,17,20,22]:
    mesh_params = {
            "chords" : [0.4, 0.4, 0.4, 0.4, 0.4],
            # "chords" : [0.4, 0.4, 0.4, 0.4, 0.4],
            "twists" :  [20*np.pi/180, 15*np.pi/180, 10*np.pi/180, 5*np.pi/180, 0],
            # "twists" : [0., 0., 0., 0.],
            # "sweeps" : [0., 0., 0., 0., 0.],
            "sweeps" : [ 0., 0, 0, 0, 0],
            # "anhedral" : [ 0., -0.06014311, -0.00896921, -0.19176416, -0.10669109],
            "anhedral" : [0., 0., 0., 0., 0.],
            "camber" :[[0.06616337, 0.01137942, 0.16060023],
                        [0.04187802, 0.58732703, 0.39288279],
                        [0.39632797, 0.39959028, 0.49270947]],
                        
            "thickness" :[[0.52800148, 0.48438062, 0.09105901],
                        [0.51649643, 0.73150217, 0.13975435],
                        [0.90253315, 0.49553675, 0.19893664]],
                        
        "number_points_chord" : 20,
        "number_points_radial" : num_radial,
        "total_radius" : user_defined["total_radius"],
        "radial_section_pos" : user_defined["radial_section_pos"],
        "offset_radial" : user_defined["offset_radial"],
        "type_radial_dist": user_defined["curve_fit_method"]
            }
    
    input_folder = os.path.join(save_folder, f"input_n_radial_{num_radial}")
    solver_folder = os.path.join(save_folder, f"solver")
    post_folder = os.path.join(save_folder, f"post_n_radial_{num_radial}")
    if not(os.path.isdir(input_folder)):
        os.mkdir(input_folder)
    if not(os.path.isdir(solver_folder)):
        os.mkdir(solver_folder)
    if not(os.path.isdir(post_folder)):
        os.mkdir(post_folder)
    
    mesh_name = f"mesh_n_chord_{num_radial}"
    
    dict_solver["Data name information"]["basename"] = solver_folder+"/sim_res"
    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim_res"
    dict_post["Data name information"]["basename"] = post_folder+"/post"
    
    x = mfun.mesh_files_thick_camber_coeffs(mesh_params, dict_geo["Mesh information"]["mesh_file"], input_folder)
    
    interf.modify_reference("reference", dict_reference, input_folder)
    interf.write_geom_file(dict_pre["File names definition"]["geo_file"],dict_geo, input_folder)
    interf.write_file_inputs("pre", dict_pre, input_folder)
    interf.write_file_inputs("solver", dict_solver, input_folder)
    interf.write_file_inputs("post", dict_post, input_folder)
    

    cur_dir = os.getcwd()
    if cur_dir != input_folder:
        os.chdir(input_folder)
        
    #dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
    #dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
    #dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
    t0 = time.time()
    # dust_pre="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust_pre"
    # dust="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust"
    # dust_post="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust_post"
    
    dust_pre="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_pre"
    dust="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust"
    dust_post="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_post"
    subprocess.run(dust_pre)
    subprocess.run(dust)
    subprocess.run(dust_post)
    t1 = time.time()
    
    times.append(t1-t0)

with open(os.path.join(save_folder,"runtime_radial.txt"), "a") as write_runtime:
    write_runtime.write(f"runtimes: {times}")