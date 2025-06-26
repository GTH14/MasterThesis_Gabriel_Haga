from optimization_propeller_blade import mesh_functions as mf
from optimization_propeller_blade import interface as interf
import numpy as np
# from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, dict_geo

class Propeller_Optimzer():
    
    def output_func(self, params, ngen):
# =============================================================================
#     Calculate the outputs for the optimization
#   -Input:
#        params: dict 
#           dictionary which containing the geometry information
#   -Outputs:
#        vibration_index
# =============================================================================
    global user_defined
    global baseline_params
# =============================================================================
# Setting up some variables for the simulation and analysis    
# =============================================================================
#    print("Starting new iteration \n")
    mesh_params = params
    mesh_params["number_points_chord"] = user_defined["number_points_chord"]
    mesh_params["number_points_radial"] = user_defined["number_points_radial"]
    mesh_params["total_radius"] = user_defined["total_radius"]
    mesh_params["offset_radial"] = user_defined["offset_radial"]
    mesh_params["radial_section_pos"] = [0, baseline_params["pos_mid_section"], 1]
#    mesh_params["airfoils_lower"] = -mesh_params["airfoils_lower"]
#    n_blades = user_defined["n_blades"]
    
    mesh_params["sweeps"] = np.concatenate(([0], mesh_params["sweeps"]))
    mesh_params["anhedral"] = np.concatenate(([0], baseline_params["anhedral"]))
#    mesh_params["twists"] = np.concatenate(([0], baseline_params["anhedral"]))
#    mesh_params["thickness"] = baseline_params["thickness"]
#    mesh_params["camber"] = baseline_params["camber"]
#    harmonic_freq = n_blades*float(user_defined["rot_rate"])/(2*np.pi)
    
    current_time_fmt = dt.datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
    current_time = dt.datetime.now().strftime("%Y-%m-%d__%H_%M_%S")
#    solver_folder = os.path.join(user_defined["results_dir_solver"], current_time+"_solver")
    
    solver_folder = user_defined["results_dir_solver"]
    post_folder = user_defined["results_dir_post"]
    gen_folder = os.path.join(user_defined["results_dir_inputs"], f"generation_{ngen}")
    input_folder = os.path.join(gen_folder, current_time+"_input")
# =============================================================================
#     Creating the folder to store the data
# =============================================================================
    if not(os.path.isdir(gen_folder)):
        os.mkdir(gen_folder)
    if not(os.path.isdir(input_folder)):
        os.mkdir(input_folder)
    if not(os.path.isdir(solver_folder)):
        os.mkdir(solver_folder)
    if not(os.path.isdir(post_folder)):
        os.mkdir(post_folder)
    
# =============================================================================
#      Simulation part    
# =============================================================================
    x ,mesh_grid, z = mf.mesh_files_thick_camber_coeffs(mesh_params, dict_geo["Mesh information"]["mesh_file"],
                                            input_folder)
    
    dict_solver["Data name information"]["basename"] = solver_folder+"/sim_res"
    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim_res"
    dict_post["Data name information"]["basename"] = post_folder+"/post"

    interf.modify_reference("reference", dict_reference, input_folder)
    interf.write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo, input_folder)
    interf.write_file_inputs("pre", dict_pre, input_folder)
    interf.write_file_inputs("solver", dict_solver, input_folder)
    interf.write_file_inputs("post", dict_post, input_folder)
    with open(input_folder+"/"+"log_file.txt", "a") as log_file:
        print("Writing the log_file with the parameters")
        log_file.write(f"\n Simulation ran in {current_time_fmt} \n")
        log_file.write("The design variables this simulation are: \n ")
        log_file.write(f"radial pos sections: {params['radial_section_pos']}\n")
        log_file.write(f"chord dist: {params['chords']}\n")
        log_file.write(f"twist dist: {params['twists']}\n")
        log_file.write(f"anhedral dist: {params['anhedral']}\n")
        log_file.write(f"sweeps dist: {params['sweeps']}\n")
        log_file.write(f"camber airfoil: {params['camber']}\n")
        log_file.write(f"thickness airfoil: {params['thickness']}\n")
    cur_dir = os.getcwd()
    if cur_dir != input_folder:
        os.chdir(input_folder)
        
    dust_pre="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_pre"
    dust="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust"
    dust_post="/scratch/ge92sos/Softwares/DUST180/dust/build/bin/dust_post"
#    dust_pre="/scratch/ge92sos/Softwares/DUST505/bin/dust_pre"
#    dust="/scratch/ge92sos/Softwares/DUST505/bin/dust"
#    dust_post="/scratch/ge92sos/Softwares/DUST505/bin/dust_post"
    try:
        subprocess.run(dust_pre)
    except Exception as e:
        print(f"Error pre-processing: {e}")
        return None, None
        
    try:
        subprocess.run(dust)
    except Exception as e:
        print(f"Error solver: {e}")
        return None, None
    try:
        subprocess.run(dust_post)
    except Exception as e:
        print(f"Error post-processing: {e}")
        return None, None
    
    if len(os.listdir(post_folder)) == 0:
#        print("Pass through here")
        os.rmdir(post_folder)
        os.rmdir(input_folder)
        return None, None
    os.chdir(cur_dir)
# =============================================================================
#     Extracting data from post-processing
# =============================================================================
#    print("Pass through file_name")
    file_name = dict_post["Data name information"]["basename"]+"_"+dict_post["analysis_loads"]["name"]+".dat"
    data = open(file_name, 'r')
    
    data = data.read().splitlines(True)

    start_index = user_defined["remove_data_start_index"]
    end_index = user_defined["remove_data_end_index"]
    
    rot_rate = user_defined["rot_rate"]
    
    loads = np.zeros((len(data[start_index:-end_index]), 6))
    thrust = np.zeros((len(data[start_index:-end_index]),1))
    torque = np.zeros((len(data[start_index:-end_index]),1))
    inclination_angle = np.pi/180*user_defined["inclination"]
    for index, line in enumerate(data[start_index:-end_index]):
        line_float = list(map(tryFloat, line.strip().split()))
        loads[index, :] = line_float[1:7]
        thrust[index] = loads[index, 0]*np.sin(inclination_angle) + loads[index, 2]*np.cos(inclination_angle)
        torque[index] = loads[index, 3]*np.sin(inclination_angle) + loads[index, 5]*np.cos(inclination_angle)
    
    mean_thrust = np.mean(thrust)
    
    power = rot_rate*torque
    
    mean_power = np.mean(power)
    
    power_coeff = mean_power/user_defined["power_coeff_denominator"]
    
    thrust_coeff = mean_thrust/user_defined["thrust_coeff_denominator"]
    
    amplitude_fx = np.max(loads[:,0])-np.min(loads[:,0])
    amplitude_fy = np.max(loads[:,1])-np.min(loads[:,1])
    amplitude_fz = np.max(loads[:,2])-np.min(loads[:,2])
    amplitude_mx = np.max(loads[:,3])-np.min(loads[:,3])
    amplitude_my = np.max(loads[:,4])-np.min(loads[:,4])
    amplitude_mz = np.max(loads[:,5])-np.min(loads[:,5])
    
    mean_fx = np.mean(loads[:,0])
    mean_fy = np.mean(loads[:,1])
    mean_fz = np.mean(loads[:,2])
    mean_mx = np.mean(loads[:,3])
    mean_my = np.mean(loads[:,4])
    mean_mz = np.mean(loads[:,5])
    if np.isnan(mean_power):
        print("Something is wrong with the simulation")
        
        return None, None
#    
    vibration_index = (np.sqrt((amplitude_fx/mean_fx)**2+
                               (amplitude_fy/mean_fy)**2+
                               (amplitude_fz/mean_fz)**2)
                    + 1/params["total_radius"]*np.sqrt(
                            (amplitude_mx/mean_mx)**2+
                            (amplitude_my/mean_my)**2+
                            (amplitude_mz/mean_mz)**2))
    
    print(f"Vibration index: {vibration_index}")
    print(f"Thrust coefficient: {thrust_coeff}")
    print(f"Power coefficient: {power_coeff}")
    with open(input_folder+"/"+"log_file.txt", "a") as log_file:
        log_file.write(f"Vibration index : {vibration_index} \n")
        log_file.write(f"Power coefficient: {power_coeff}")
        log_file.write(f"Thrust coefficient: {thrust_coeff} \n")

    with open(user_defined["results_dir_optimization"]+"/"+"results.dat", "a") as output_file:
        output_file.write(f"{current_time} {vibration_index} {power_coeff} \n")
        print("Saving the Vibration Index, Power Coeff and Thrust Coeff\n")
            
    np.savetxt(f"{input_folder}/mesh_grid_chord.txt", mesh_grid[0])
    np.savetxt(f"{input_folder}/mesh_grid_radial.txt", mesh_grid[1])
    np.savetxt(f"{input_folder}/mesh_grid_height.txt", mesh_grid[2])
    
    return vibration_index, power_coeff