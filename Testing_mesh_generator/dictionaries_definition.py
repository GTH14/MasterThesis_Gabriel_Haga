dict_pre = {"comp_name" : "blade" , #r
 "geo_file" : "blade.in", #r  
 "ref_tag" : "rotor", #r
 "file_name" : "blade_geometry.h5 ", #r 
 "tol_se_wing" : "", 
 "inner_product_te" : ""
 }


dict_geo = {"mesh_file" : "./mesh/blade", #r
 "mesh_file_type" : "basic", #r
 "el_type" : "p" , #r
 "mesh_symmetry" : "",
 "symmetry_point" : "",
 "symmetry_normal" : "",
 "mesh_mirror" : "",
 "mirror_point" : "",
 "mirror_normal" : "",
 "tol_se_wing" : "",
 "inner_product_te:" : "",
 "proj_te" : "",
 "proj_te_dir" : "",
 "proj_te_dir" : "",
 "suppress_te" : "",
 "scale_te" : "",
 "section_name" : "",
 "offset" : "",
 "scaling_factor" : ""
}

dict_solver = {"basename" : "./dust_out/sim", #r
 "basename_debug" : "./dust_out/debug_sim",
 "debug_level" : "3",
 "tstart" : "0.0", #r
 "tend" : "2.6", #r
 "timesteps" : "", #r if dt not defined
 "dt" : "0.05", #r if timesteps not defined
 "dt_out" : "0.05", #r
 "dt_debug_out" : "",
 "output_start" : "T", 
 "output_detailed_geo" : "T",
 "restart_from_file" : "",
 "restart_file" : "",
 "reset_time" : "",
 "reference_file" : "reference.in", #r obs.: this file should be written manually according to the references frames you want to define
 # a default file was written previously based on the most cases
 "geometry_file" : "blade_geometry.h5", #r
 "u_inf" : "(/0.0, 0.0, 0.0/)", 
 "u_ref" : "1.0", 
 "P_inf" : "96260.0",
 "rho_inf" : "1.1518", 
 "a_inf" : "342.029",
 "mu_inf" : "0.00001827",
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
 "autoscale_te" : "",
 "far_field_ratio_doublet" : "",
 "far_field_ratio_source" : "",
 "doublet_threshold" : "",
 "rankine_rad" : "",
 "vortex_rad" : "",
 "k_vortex_rad" : "",
 "cutoff_rad" : "",
 "vortstretch" : "",
 "vortstretch_from_elems" : "",
 "diffusion" : "",
 "turbulent_viscosity" : "",
 "penetration_avoidance" : "",
 "penetration_avoidance_check_radius" : "",
 "penetration_avoidance_element_radius" : "",
 "divergence_filtering" : "",
 "filter_time_scale" : "",
 "fmm" : "T",
 "fmm_panels" : "",
 "viscosity_effects" : "",
 "particles_redistribution" : "",
 "particles_redistribution_ratio" : "",
 "octree_level_solid" : "",
 "HCAS" : "",
 "HCAS_time" : "",
 "HCAS_velocity" : "",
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

dict_post = {"data_basename" : "./dust_out/sim", #r
 "basename" : "./dust_post_out/post", #r
 "far_field_ratio_doublet" : "",
 "far_field_ratio_source" : "", 
 "doublet_threshold" : "",
 "rankine_rad" : "",
 "vortex_rad" : "", 
 "cutoff_rad" : "",
 "analysis" : #r
 {"type" : "viz" , #r
 "name" : "visual_pressure", #r
 "start_res" : "1", #r
 "end_res" : "53", #r
 "step_res" : "1", #r
 "format" : "tecplot", #r
 "variable" : "pressure", #r
 "wake" : "T",
 "separate_wake" : "",
 "average" : "",
 "avg_res" : "",
 "component" : ""
 },
# For integral loads
"analysis1" : #r
 {"type" : "integral_loads" , #r
 "name" : "tec_loads", #r
 "start_res" : "1", #r
 "end_res" : "53", #r
 "step_res" : "1", #r
 "format" : "tecplot", #r
 "component" : "blade", #r
 "average" : "",
 "wake" : "T",
 "reference_tag" : "0"
 },
 "analysis2" : #r
 {"type" : "integral_loads" , #r
 "name" : "dat_loads", #r
 "start_res" : "1", #r
 "end_res" : "53", #r
 "step_res" : "1", #r
 "format" : "dat", #r
 "component" : "blade", #r
 "average" : "",
 "reference_tag" : "0"
 }  
}
 
dict_reference = {"n_blades" : "2"}



mesh_params = {
        "chords" : [0.3, 0.25, 0.2, 0.15],
#        "twists" : [0, 0.01, 0.03, 0.05],
        "twists" : [0, 0, 0, 0],
        "sweeps" : [0, 0.05, 0.1, 0.15],
        "anhedral" : [0, 0, 0, 0],
        "airfoils_upper" : [[0.206, 0.2728, 0.2292], 
                            [0.206, 0.2728, 0.2292],
                            [0.206, 0.2728, 0.2292],
                            [0.206, 0.2728, 0.2292]],
        "airfoils_lower" : [[-0.1294, -0.0036, -0.0666], 
                            [-0.1294, -0.0036, -0.0666],
                            [-0.1294, -0.0036, -0.0666],
                            [-0.1294, -0.0036, -0.0666]],
        "number_points_chord" : 5,
        "number_points_radial" : 10,
        "total_radius" : 2
        }