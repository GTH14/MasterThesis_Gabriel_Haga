import subprocess
from write_file_inputs import *

def interface():
    dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
    dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
    dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"

    subprocess.run(dust_pre)
    
dict_pre = {"comp_name" : "blade1",
 "geo_file" : "parametric_test.in", 
 "ref_tag" : "Right",
 "file_name" : "geo_input.h5", 
 "tol_se_wing" : "", 
 "inner_product_te" : ""
 }
 
 dict_solver = {"basename" : "",
 "basename_debug" : "",
 "debug_level" : "",
 "tstart" : "",
 "tend" : "",
 "timesteps" : "",
 "dt" : "",
 "dt_out" : "",
 "dt_debug_out" : "",
 "output_start" : "",
 "output_detailed_geo" : "",
 "restart_from_file" : "",
 "restart_file" : "",
 "reset_time" : "",
 "reference_file" : "",
 "geometry_file" : "",
 "u_inf" : "",
 "u_ref" : "",
 "P_inf" : "",
 "rho_inf" : "",
 "a_inf" : "",
 "mu_inf" : "",
 "rho_inf" : "",
 "n_wake_panels" : "",
 "n_wake_particles" : "",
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
 "fmm" : "",
 "fmm_panels" : "",
 "viscosity_effects" : "",
 "particles_redistribution" : "",
 "particles_redistribution_ratio" : "",
 "octree_level_solid" : "",
 "HCAS" : "",
 "HCAS_time" : "",
 "HCAS_velocity" : "",
 "box_length" : "",
 "n_box" : "",
 "octree_origin" : "",
 "n_octree_levels" : "",
 "min_octree_part" : "",
 "multipole_degree" : "",
 "dyn_layers" : "",
 "nmax_octree_levels" : "",
 "leaves_time_ratio" : "" 
}


write_file_inputs("pre", dict_pre)
interface()

