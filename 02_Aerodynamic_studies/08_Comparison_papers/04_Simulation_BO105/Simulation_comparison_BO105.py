import datetime as dt
import os
import subprocess
import numpy as np
import mesh_main_mod as mg
import write_file_inputs as wf
from scipy.spatial.transform import Rotation as R
dict_pre = {
    "File names definition" : 
    {
        "comp_name" : "BO105_blade" , #r
        "geo_file" : "BO105_blade.in", #r  
        "ref_tag" : "rotor", #r
        "file_name" : "BO105_blade_input.h5" #r 
    },
    "Trailing edge options" : 
    {
        "tol_se_wing" : "0.0001", 
        "inner_product_te" : "-0.8" 
    }
 }
dict_geo = {"Mesh information" : 
            {"mesh_file" : "BO105_blade_mesh", #r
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
                 "tol_se_wing" : "0.0001",
                 "inner_product_te:" : "-0.8",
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
        "geometry_file" : "BO105_blade_input.h5"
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
        "end_res" : "1081", #r
        "step_res" : "1", #r
        "format" : "vtk", #r
        "variable" : "pressure", #r
        "wake" : "T",
        "separate_wake" : "",
        "average" : "",
        "avg_res" : "",
        "component" : "BO105_blade"
    },
            
# For integral loads
    "analysis_loads" : {
        "type" : "integral_loads" , #r
        "name" : "dat_loads_base", #r
        "start_res" : "1", #r
        "end_res" : "1081", #r
        "step_res" : "1", #r
        "format" : "dat", #r
        "component" : "BO105_blade", #r
        "average" : "",
        "wake" : "",
        "reference_tag" : "0"
    }
}
 
dict_reference = {"rot_rate" : "130.89969389957471",
                  "rot_axis" : "(/0, 0, 1/)",
                  "n_blades" : "2",
                  "collective" : "0",
}

total_radius = 2
radius = total_radius-0.35
offset = 0.35
pos_sweep = (0.938875-0.17)/(1-0.17)
mesh_params = {
        "chords" : [0.121, 0.121, 0.121],
#        "twists" : [0, 0.01, 0.03, 0.05],
        "twists" : [-5.3*3.14/180, 2.4*3.14/180],
        "sweeps" : [0, 0.0],
        "anhedral" : [0, 0.0],
        "airfoils_upper" : [[0.243376  , 0.17846645, 0.16121907, 0.18088489],
                            [0.243376  , 0.17846645, 0.16121907, 0.18088489]],
        "airfoils_lower" : [[-0.14466528, -0.1195113 , -0.08201633, -0.17325168,
                             -0.08016758, -0.11144033], 
                            [-0.14466528, -0.1195113 , -0.08201633, -0.17325168,
                             -0.08016758, -0.11144033]],
        "number_points_chord" : 20,
        "number_points_radial" : 30,
        "total_radius" : radius,
        "radial_section_pos" : [0, 1],
        "offset_radial" : offset
        }
radial_dist = np.linspace(0, np.pi/2, mesh_params["number_points_radial"])
radial_dist = np.sin(radial_dist)
sweep_dist = np.zeros((1,mesh_params["number_points_radial"]))
index_sweep = np.argwhere(radial_dist-pos_sweep>=0)
sweep_dist[0,index_sweep[0][0]:] = np.tan(20*np.pi/180)*(radial_dist[index_sweep[0][0]:] - pos_sweep)*radius
sweep_dist = np.transpose(sweep_dist)
n_blades = 4
rot_rate = 1040
advance_ratio = 0.149
free_speed = advance_ratio*total_radius*rot_rate*2*np.pi/60
step_angle = 5
num_rotation = 5
num_step = int(5*360/step_angle+1)
time_step = step_angle/360*60/rot_rate
time_end = num_rotation*60/rot_rate
particle_box_min = -total_radius*np.array([4, 4, 4])
particle_box_max = total_radius*np.array([4, 4, 4])

rot_matrix = R.from_euler("y", 5.3, degrees = True)
rot_matrix = rot_matrix.as_matrix()
rot_axis = np.matmul(rot_matrix, np.array([0, 0, 1]))
rot_axis = "(/" + str(rot_axis.tolist())[1:-2] + "/)"
# =============================================================================
# Folder creation
# =============================================================================
results_folder = "/scratch/ge92sos/Results/02_Aerodynamic_studies/03_Validation"
name_std = "BO105_descent_flight"
solver_folder =  os.path.join(results_folder, name_std+"_solver")
post_folder = os.path.join(results_folder, name_std+"_post")
input_folder = os.path.join(results_folder, name_std+"_input")
#
#if not(os.path.isdir(input_folder)):
#     os.mkdir(input_folder)
#if not(os.path.isdir(solver_folder)):
#    os.mkdir(solver_folder)
#if not(os.path.isdir(post_folder)):
#    os.mkdir(post_folder)
#
#mg.mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"], input_folder)
dict_solver["Data name information"]["basename"] = solver_folder+"/sim_res"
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
wf.modify_reference("reference", dict_reference, input_folder)
wf.write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo, input_folder)
wf.write_file_inputs("pre", dict_pre, input_folder)
wf.write_file_inputs("solver", dict_solver, input_folder)
wf.write_file_inputs("post", dict_post, input_folder)

cur_dir = os.getcwd()
if cur_dir != input_folder:
    os.chdir(input_folder)
    
#dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
#dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
#dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
#dust_pre="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_pre"
#dust="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust"
#dust_post="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_post"
#
#subprocess.run(dust_pre)
#subprocess.run(dust)
#subprocess.run(dust_post)