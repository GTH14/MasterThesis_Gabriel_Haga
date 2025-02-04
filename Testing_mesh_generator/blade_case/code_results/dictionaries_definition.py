dict_pre = {
    "File names definition" : 
    {
        "comp_name" : "blade" , #r
        "geo_file" : "blade.in", #r  
        "ref_tag" : "rotor", #r
        "file_name" : "geo_input.h5 " #r 
    },
    "Trailing edge options" : 
    {
        "tol_se_wing" : "", 
        "inner_product_te" : "" 
    }
 }

mesh_params = {
       "chords" : [0.1, 0.1, 0.1, 0.1, 0.06],

       "twists" : [0*3.14/180, 5.28571429*3.14/180, 10*3.14/180],
    #    "twists" : [0, 30*3.14/180, 60*3.14/180, 90*3.14/180],
       "sweeps" : [0, 0, -0.009993783750535239],
    #    "anhedral" : [3.14*45/180, 3.14*45/180, 3.14*45/180, 3.14*45/180],
       "anhedral" : [0, 0, 0, 0],
#       "airfoils_upper" : [[0.243376,0.178466,0.161219,0.180885], 
#                           [0.243376,0.178466,0.161219,0.180885],
#                           [0.243376,0.178466,0.161219,0.180885]],
#       "airfoils_lower" : [[-0.101112,-0.12269,-0.116449,-0.117306], 
#                           [-0.101112,-0.12269,-0.116449,-0.117306],
#                           [-0.101112,-0.12269,-0.116449,-0.117306]],
       "airfoils_upper" : [[0.170374, 0.160207, 0.143643, 0.166426, 0.110476, 0.179433], 
                           [0.170374, 0.160207, 0.143643, 0.166426, 0.110476, 0.179433],
                           [0.170374, 0.160207, 0.143643, 0.166426, 0.110476, 0.179433]],
       "airfoils_lower" : [[-0.170374, -0.160207, -0.143643, -0.166426, -0.110476, -0.179433], 
                           [-0.170374, -0.160207, -0.143643, -0.166426, -0.110476, -0.179433],
                           [-0.170374, -0.160207, -0.143643, -0.166426, -0.110476, -0.179433]],
       "number_points_chord" : 20,
       "number_points_radial" : 20,
       "total_radius" : 1.4,
       "radial_section_pos" : [0, 0.74/1.4, 1],
       "offset_radial" : 0.284
       }

dict_geo = {"Mesh information" : 
            {"mesh_file" : "blade_mesh_", #r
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
                 "tol_se_wing" : "",
                 "inner_product_te:" : "",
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
    "execution_parameters": {
        "basename" : "./dust_out/sim", #r
        "basename_debug" : "./dust_out/debug_sim",
        "debug_level" : "3"
    },
    "time_parameters": {
        "tstart" :  "0.0", #r
        "tend" : "0.52", #r
        "timesteps" : "", #r if dt not defined
        "dt" : "0.0026", #r if timesteps not defined
        "dt_out" : "0.0026", #r
        "dt_debug_out" : "",
        "output_start" : "T",
        "output_detailed_geo" : "T"
    },
    "restart_parameters": {
        "restart_from_file" : "",
        "restart_file" : "",
        "reset_time" : ""
    },
    "input_files": {
        "reference_file" : "reference.in", #r obs.: this file 
# should be written manually according to the references frames you want to define
# a default file was written previously based on the most cases
        "geometry_file" : "geo_input.h5"
    },
    "stream_parameters": {
        "u_inf" : "(/0.0, 0.0, 0.0/)",
        "u_ref" : "1",
        "P_inf" : "96260.0",
        "rho_inf" : "1.1518",
        "a_inf" : "342.029",
        "mu_inf" : "0.00001827"
    },
    "wake_parameters": {
        "n_wake_panels" : "1",
        "n_wake_particles" : "1000000",
        "ndt_update_wake" : "",
        "particles_box_min" : "(/-20.0, -20.0, -1.669/)",
        "particles_box_max" : "(/20.0, 20.0, 0.01/)",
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
        "HCAS_velocity" : ""
    },
    "box_length_parameters": {
        "box_length" : "20.0",
        "n_box" : "(/2, 2, 2/)",
        "octree_origin" : "(/-20.0, -20.0, -20.0/)",
        "n_octree_levels" : "5",
        "min_octree_part" : "5",
        "multipole_degree" : "2",
        "dyn_layers" : "",
        "nmax_octree_levels" : "",
        "leaves_time_ratio" : ""
    }
}




# dict_solver = {"basename" : "./Outputs/wing", #r
#  "basename_debug" : "",
#  "debug_level" : "",
#  "tstart" : "0.0", #r
#  "tend" : "30.0", #r
#  "timesteps" : "", #r if dt not defined
#  "dt" : "0.5", #r if timesteps not defined
#  "dt_out" : "0.5", #r
#  "dt_debug_out" : "",
#  "output_start" : "T", 
#  "output_detailed_geo" : "",
#  "restart_from_file" : "",
#  "restart_file" : "",
#  "reset_time" : "",
#  "reference_file" : "References.in", #r obs.: this file should be written manually according to the references frames you want to define
#  # a default file was written previously based on the most cases
#  "geometry_file" : "geo_input.h5", #r
#  "u_inf" : "(/0.1, 0.0, 0.0/)", 
#  "u_ref" : "", 
#  "P_inf" : "",
#  "rho_inf" : "", 
#  "a_inf" : "",
#  "mu_inf" : "",
#  "n_wake_panels" : "65",
#  "n_wake_particles" : "10000000",
#  "ndt_update_wake" : "",
#  "particles_box_min" : "",
#  "particles_box_max" : "",
#  "implicit_panel_scale" : "",
#  "implicit_panel_min_vel" : "",
#  "rigid_wake" : "",
#  "rigid_wake_vel" : "",
#  "join_te" : "", 
#  "join_te_factor" : "",
#  "refine_wake" : "",
#  "k_refine" : "",
#  "autoscale_te" : "",
#  "far_field_ratio_doublet" : "",
#  "far_field_ratio_source" : "",
#  "doublet_threshold" : "",
#  "rankine_rad" : "",
#  "vortex_rad" : "",
#  "k_vortex_rad" : "",
#  "cutoff_rad" : "",
#  "vortstretch" : "F",
#  "vortstretch_from_elems" : "",
#  "diffusion" : "F",
#  "turbulent_viscosity" : "",
#  "penetration_avoidance" : "",
#  "penetration_avoidance_check_radius" : "",
#  "penetration_avoidance_element_radius" : "",
#  "divergence_filtering" : "",
#  "filter_time_scale" : "",
#  "fmm" : "F",
#  "fmm_panels" : "",
#  "viscosity_effects" : "",
#  "particles_redistribution" : "",
#  "particles_redistribution_ratio" : "",
#  "octree_level_solid" : "",
#  "HCAS" : "",
#  "HCAS_time" : "",
#  "HCAS_velocity" : "",
#  "box_length" : "",
#  "n_box" : "",
#  "octree_origin" : "",
#  "n_octree_levels" : "",
#  "min_octree_part" : "",
#  "multipole_degree" : "",
#  "dyn_layers" : "",
#  "nmax_octree_levels" : "",
#  "leaves_time_ratio" : "" 
# }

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
 
 "analysis" : #r
    {
        "type" : "viz" , #r
        "name" : "visual_pressure_mesh", #r
        "start_res" : "1", #r
        "end_res" : "102", #r
        "step_res" : "1", #r
        "format" : "vtk", #r
        "variable" : "Pressure", #r
        "wake" : "T",
        "separate_wake" : "",
        "average" : "",
        "avg_res" : "",
        "component" : ""
    },
# For integral loads
"analysis1" : #r
    {   
        "type" : "integral_loads" , #r
        "name" : "dat_loads_base", #r
        "start_res" : "1", #r
        "end_res" : "102", #r
        "step_res" : "1", #r
        "format" : "dat", #r
        "component" : "blade", #r
        "average" : "",
        "wake" : "",
        "reference_tag" : "0"
    },
# "analysis2" : #r
# {"type" : "integral_loads" , #r
# "name" : "dat_loads", #r
# "start_res" : "1", #r
# "end_res" : "4000", #r
# "step_res" : "1", #r
# "format" : "dat", #r
# "component" : "blade", #r
# "average" : "",
# "reference_tag" : "0"
# }  
}
 
dict_reference = {
}