import datetime as dt
import os
import subprocess
import numpy as np
from optimization_propeller_blade import mesh_functions as mf
from optimization_propeller_blade import interface_functions as inter_f
from scipy.spatial.transform import Rotation as R
dict_pre = {
    "File names definition" : 
    {
        "comp_name" : "propeller_yang" , #r
        "geo_file" : "propeller_yang.in", #r  
        "ref_tag" : "rotor", #r
        "file_name" : "propeller_yang_input.h5" #r 
    },
    "Trailing edge options" : 
    {
        "tol_se_wing" : "0.000001", 
        "inner_product_te" : "-0.9" 
    }
 }
dict_geo = {"Mesh information" : 
            {"mesh_file" : "propeller_yang", #r
             "mesh_file_type" : "basic", #r
             "el_type" : "p"  #r
             },
             "Mesh symmetry options" :
             {
                 "mesh_symmetry" : "",
                "symmetry_point" : "",
                "symmetry_normal" : "" 
             },
             "Mesh mirror options": 
             {
                 "mesh_mirror" : "",
                 "mirror_point" : "",
                 "mirror_normal" : ""
             },
             "Trailing edge options" :
             {
                 "tol_se_wing" : "0.000001",
                 "inner_product_te:" : "-0.9",
                 "proj_te" : "",
                 "proj_te_dir" : "",
                 "proj_te_dir" : "",
                 "suppress_te" : "",
                 "scale_te" : ""   
             },
             "Additional options" :
             {
                 "section_name" : "",
                 "offset" : "",
                 "scaling_factor" : ""   
             }
}

dict_solver =  {
    "Data name information": {
        "basename" : "./dust_out/sim", #r
        "basename_debug" : "",
        "debug_level" : ""
    },
    "Time parameters": {
        "tstart" :  "0.0", #r
        "tend" : "0.72", #r
        "timesteps" : "", #r if dt not defined
        "dt" : "0.0006666666666666666", #r if timesteps not defined
        "dt_out" : "0.0006666666666666666", #r
        "dt_debug_out" : "",
        "output_start" : "T",
        "output_detailed_geo" : "T"
    },
    "Restart parameters": {
        "restart_from_file" : "",
        "restart_file" : "",
        "reset_time" : ""
    },
    "Input files": {
        "reference_file" : "reference.in", #r obs.: this file 
# should be written manually according to the references frames you want to define
# a default file was written previously based on the most cases
        "geometry_file" : "propeller_yang_input.h5"
    },
    "stream_parameters": {
        "u_inf" : "(/0, 0.0, 0.0/)",
        "u_ref" : "",
        "P_inf" : "",
        "rho_inf" : "",
        "a_inf" : "",
        "mu_inf" : ""
    },
    "wake_parameters": {
        "n_wake_panels" : "1",
        "n_wake_particles" : "1000000",
        "ndt_update_wake" : "",
        "particles_box_min" : "",
        "particles_box_max" : "",
        "implicit_panel_scale" : "",
        "implicit_panel_min_vel" : "",
        "rigid_wake" : "",
        "rigid_wake_vel" : "",
        "join_te" : "",
        "join_te_factor" : "",
        "refine_wake" : "",
        "k_refine" : "",
        "autoscale_te" : ""
    },
    "model_parameters": {
        "far_field_ratio_doublet" : "",
        "far_field_ratio_source" : "",
        "doublet_threshold" : "",
        "rankine_rad" : "",
        "vortex_rad" : "",
        "k_vortex_rad" : "",
        "cutoff_rad" : ""
    },
    "additional_models_to_use": {
        "vortstretch" : "",
        "vortstretch_from_elems" : "",
        "diffusion" : "",
        "turbulent_viscosity" : "",
        "penetration_avoidance" : "",
        "penetration_avoidance_check_radius" : "",
        "penetration_avoidance_element_radius" : "",
        "divergence_filtering" : "",
        "filter_time_scale" : ""
    },
    "Fast_multipole_parameters": {
        "fmm" : "T",
        "fmm_panels" : "",
        "viscosity_effects" : "",
        "particles_redistribution" : "",
        "particles_redistribution_ratio" : "",
        "octree_level_solid" : "",
        "HCAS" : "",
        "HCAS_time" : "",
        "HCAS_velocity" : "",
        "box_length" : "20",
        "n_box" : "(/2, 2, 2/)",
        "octree_origin" : "(/-20, -20, -20/)",
        "n_octree_levels" : "5",
        "min_octree_part" : "5",
        "multipole_degree" : "2",
        "dyn_layers" : "",
        "nmax_octree_levels" : "",
        "leaves_time_ratio" : ""
    }
}

dict_post = {
    "Data name information" : {
        "data_basename" : "./dust_out/sim", #r
        "basename" : "./dust_post_out/post", #r
    },
    "Model parameters" : {
        "far_field_ratio_doublet" : "",
        "far_field_ratio_source" : "",
        "doublet_threshold" : "",
        "rankine_rad" : "",
        "vortex_rad" : "", 
        "cutoff_rad" : ""
    },
# Pressure visualization
    "analysis" : {
        "type" : "viz" , #r
        "name" : "visual_pressure_mesh", #r
        "start_res" : "1", #r
        "end_res" : "361", #r
        "step_res" : "1", #r
        "format" : "vtk", #r
        "variable" : "pressure", #r
        "wake" : "T",
        "separate_wake" : "",
        "average" : "",
        "avg_res" : "",
        "component" : "propeller_yang"
    },
            
# For integral loads
    "analysis_loads" : {
        "type" : "integral_loads" , #r
        "name" : "dat_loads_base", #r
        "start_res" : "1", #r
        "end_res" : "361", #r
        "step_res" : "1", #r
        "format" : "dat", #r
        "component" : "propeller_yang", #r
        "average" : "",
        "wake" : "",
        "reference_tag" : "rotor"
    }
}
 
dict_reference = {"rot_rate" : "628.3185307179587",
                  "rot_axis" : "(/0, 0, 1/)",
                  "n_blades" : "2",
                  "collective" : "0",
}

total_radius = 0.103
radius = total_radius - 0.01
offset = 0.01
pos1 = (0.02-offset)/radius
pos_sweep = (0.938875-0.17)/(1-0.17)
mesh_params = {
#        "chords" : [ 0.02012726,  0.02411885,  0.05425498, -0.01174869,  0.03738836,
#                    0.01652767,  0.00957422,  0.01878077,  0.01224084],
#        "twists" : [-0.4328111 , -0.28827069, -0.74262224,  0.25796101, -0.69356113,
#                    -0.03607709, -0.26916929, -0.19037589, -0.16346842],]
        "chords" : [0.0200658 , 0.03655162, 0.02395302, 0.01437965, 0.01753205,
                    0.0163425 , 0.01246676],
#        "twists" : [-0.43330032, -0.38101795, -0.31500218, -0.30741125, -0.2215414 ,
#                    -0.23208435, -0.18042127],
        "twists" : [-0.43267733, -0.33750972, -0.57847978,  0.08908208, -0.52884082,
                    -0.1004348 , -0.22630284, -0.16234838],
        "sweeps" : [0, 0, 0],
        "anhedral" : [0, 0.0, 0.0],
        "airfoils_upper" : [[0.25374665, 0.26294999, 0.24092025, 0.25707778],
                            [0.13978718, 0.19305449, 0.15873001, 0.23247171, 0.1915706 ,
                             0.1848626 , 0.31931703],
                            [0.13978718, 0.19305449, 0.15873001, 0.23247171, 0.1915706 ,
                             0.1848626 , 0.31931703]],
        "airfoils_lower" : [[-0.20161191, -0.13982113, -0.13190429, -0.11624879],
<<<<<<< HEAD
                            [-0.09674852, -0.01351113, -0.0084045 ,  0.06236073, -0.00848467,
                             0.13356781, -0.0222754 ],
                            [-0.09674852, -0.01351113, -0.0084045 ,  0.06236073, -0.00848467,
                             0.13356781, -0.0222754 ]],
        "number_points_chord" : 20,
        "number_points_radial" : 26, 
=======
                            [-0.10623434, -0.00613739, -0.01073507,  0.04907101,  0.03577887,
                             0.08319845,  0.06246967],
                            [-0.10623434, -0.00613739, -0.01073507,  0.04907101,  0.03577887,
                             0.08319845,  0.06246967]],
        "number_points_chord" : 35,
        "number_points_radial" : 30,
>>>>>>> 89d808a05c880940123bef42725a3f02ec26cb35
        "total_radius" : radius,
        "radial_section_pos" : [0, pos1, 1],
        "offset_radial" : offset
        }

# =============================================================================
# Simulation parameters
# =============================================================================
n_blades = 2
rot_rate = 6000
free_speed = 20
step_angle = 3
num_rotation = 5
num_step = int(5*360/step_angle+1)
time_step = step_angle/360*60/rot_rate
time_end = num_rotation*60/rot_rate
particle_box_min = -total_radius*np.array([3, 3, 3])
particle_box_max = total_radius*np.array([3, 3, 3])

rot_matrix = R.from_euler("y", -10, degrees = True)
rot_matrix = rot_matrix.as_matrix()
rot_axis = np.matmul(rot_matrix, np.array([0, 0, 1]))
rot_axis = "(/" + str(rot_axis.tolist())[1:-2] + "/)"
# =============================================================================
# Folder creation and input files writing
# =============================================================================
results_folder = "/scratch/ge92sos/Results/02_Aerodynamic_studies/03_Validation"
#results_folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation"
name_std = "propeller_Yang_refined"
solver_folder =  os.path.join(results_folder, name_std+"_solver")
post_folder = os.path.join(results_folder, name_std+"_post")
input_folder = os.path.join(results_folder, name_std+"_input")
#
if not(os.path.isdir(input_folder)):
     os.mkdir(input_folder)
if not(os.path.isdir(solver_folder)):
    os.mkdir(solver_folder)
if not(os.path.isdir(post_folder)):
    os.mkdir(post_folder)
    
mesh, mesh_grid = mf.mesh_generator_airfoil_coeffs_mod_prop(mesh_params)
connectivty_matrix = mf.create_connectivity_matrix(mesh_params["number_points_chord"],
                                            mesh_params["number_points_radial"])

name_file = dict_geo["Mesh information"]["mesh_file"]
np.savetxt(f"{input_folder}/{name_file}rr.dat", mesh, fmt=['%.15f', '%.15f', '%.15f'])
np.savetxt(f"{input_folder}/{name_file}ee.dat", connectivty_matrix, fmt=['%d', '%d', '%d', '%d'])

dict_solver["Data name information"]["basename"] = solver_folder+"/sim_res"
dict_solver["Time parameters"]["dt_out"] = str(time_step)
dict_solver["Time parameters"]["dt"] = str(time_step)
dict_solver["Time parameters"]["tend"] = str(time_end)
dict_solver["stream_parameters"]["u_inf"] = f"(/{free_speed}, 0., 0. /)"
dict_solver["wake_parameters"]["particles_box_min"] = "(/" + str(particle_box_min.tolist())[1:-1] + "/)"
dict_solver["wake_parameters"]["particles_box_max"] = "(/" + str(particle_box_max.tolist())[1:-1] + "/)"
dict_post["Data name information"]["data_basename"] = solver_folder+"/sim_res"
dict_post["Data name information"]["basename"] = post_folder+"/post"
dict_post["analysis"]["end_res"] = str(num_step)
dict_reference["rot_rate"] = str(rot_rate*2*np.pi/60)
dict_reference["n_blades"] = str(n_blades)
dict_reference["rot_axis"] = rot_axis

inter_f.modify_reference("reference", dict_reference, input_folder)
inter_f.write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo, input_folder)
inter_f.write_file_inputs("pre", dict_pre, input_folder)
inter_f.write_file_inputs("solver", dict_solver, input_folder)
inter_f.write_file_inputs("post", dict_post, input_folder)

cur_dir = os.getcwd()
if cur_dir != input_folder:
    os.chdir(input_folder)
#    
#dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
#dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
#dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"

dust_pre="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust_pre"
dust="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust"
dust_post="/scratch/ge92sos/Softwares/DUST150/dust/build/bin/dust_post"
    
#dust_pre="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_pre"
#dust="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust"
#dust_post="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_post"

subprocess.run(dust_pre)
subprocess.run(dust)
subprocess.run(dust_post)
