dict_pre = {
    "File names definition" : 
    {
        "comp_name" : "blade" , #r
        "geo_file" : "blade.in", #r  
        "ref_tag" : "rotor", #r
        "file_name" : "blade_input.h5 " #r 
    },
    "Trailing edge options" : 
    {
        "tol_se_wing" : "", 
        "inner_product_te" : "-0.9" 
    }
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
                 "tol_se_wing" : "0.001",
                 "inner_product_te:" : "-0.9",
                 "proj_te" : "",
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
        "basename" : "", #r
        "basename_debug" : "",
        "debug_level" : ""
    },
    "time_parameters": {
        "tstart" :  "0.0", #r
        "tend" : "0.1", #r
        "timesteps" : "", #r if dt not defined
        "dt" : "0.0002778", #r if timesteps not defined
        "dt_out" : "0.0002778", #r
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
        "geometry_file" : "blade_input.h5"
    },
    "stream_parameters": {
        "u_inf" : "(/0.0, 89.4, 0.0/)",
        "u_ref" : "",
        "P_inf" : "",
        "rho_inf" : "1.002",
        "a_inf" : "345.477",
        "mu_inf" : ""
    },
    "wake_parameters": {
        "n_wake_panels" : "1",
        "n_wake_particles" : "1000000",
        "ndt_update_wake" : "",
        "particles_box_min" :"(/-4,-4,-4/)",
        "particles_box_max" : "(/4,4,4/)",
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
        "vortstretch_from_elems" : "T",
        "diffusion" : "",
        "turbulent_viscosity" : "",
        "penetration_avoidance" : "",
        "penetration_avoidance_check_radius" : "",
        "penetration_avoidance_element_radius" : "",
        "divergence_filtering" : "",
        "viscosity_effects" : "",
        "filter_time_scale" : ""
    },
    "Fast_multipole_parameters": {
        "fmm" : "T",
        "fmm_panels" : "",
        "particles_redistribution" : "",
        "particles_redistribution_ratio" : "",
        "octree_level_solid" : "",
        "HCAS" : "",
        "HCAS_time" : "",
        "HCAS_velocity" : "",
        "box_length" : "20.0",
        "n_box" : "(/2, 2, 2/)",
        "octree_origin" : "(/-20.0, -20.0, -3.0/)",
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
        "data_basename" : "", #r
        "basename" : "", #r
    },
    "Model parameters" : {
        "far_field_ratio_doublet" : "",
        "far_field_ratio_source" : "",
        "doublet_threshold" : "",
        "rankine_rad" : "",
        "vortex_rad" : "", 
        "cutoff_rad" : ""
    },
# 
# "analysis" : #r
#    {
#        "type" : "viz" , #r
#        "name" : "visual_pressure_mesh", #r
#        "start_res" : "1", #r
#        "end_res" : "361", #r1
#        "step_res" : "1", #r
#        "format" : "vtk", #r
#        "variable" : "pressure", #r
#        "wake" : "T",
#        "separate_wake" : "",
#        "average" : "",
#        "avg_res" : "",
#        "component" : ""
#    },
"analysis_dat_pressure" : #r
    {
        "type" : "sectional_loads" , #r
        "name" : "dat_sectional", #r
        "start_res" : "1", #r
        "end_res" : "2", #r1
        "step_res" : "1", #r
        "format" : "dat", #r
        "component" : "blade__01",
        "axis_nod" : "(/0., 0., 0./)",
        "axis_mom" : "(/0., 1, 0./)",
        "axis_dir" : "(/0., 1., 0./)",
        "box_sect" : 
            {
                "ref_node": "(/-0.0346361, 0.42, 0.0/)",
                "face_vec" : "(/1., 0., 0.0/)",
                "face_bas" : "(/0.14, 0.14/)",
                "face_hei" : "(/0.016, 0.016 /)",
                "span_vec" : "(/0., 1., 0./)",
                "span_len" : "2.1",
                "num_sect" : "3",
                "reshape_box" : "T"
                }
        

    },
# For integral loads
"analysis1" : #r
    {   
        "type" : "integral_loads" , #r
        "name" : "dat_loads_base", #r
        "start_res" : "1", #r
        "end_res" : "361", #r
        "step_res" : "1", #r
        "format" : "dat", #r
        "component" : "blade", #r
        "average" : "",
        "wake" : "",
        "reference_tag" : "0"
    }
     
#"analysis1" : 
#    {
#        "type" : "aeroacoustics",
#        "name" : "dat_acoustic",
#        "start_res" : "1",
#        "end_res" : "101", #r
#        "step_res" : "1", #r
#        "format" : "dat",
#        "component" : "blade"
#    }
}
 
dict_reference = {"rot_rate" : "106",
                  "rot_axis" : "(/0, 0, 1/)",
                  "n_blades" : 4
}
