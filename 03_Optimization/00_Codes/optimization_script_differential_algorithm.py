import os
import subprocess
import datetime as dt
import time
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np
import openmdao.api as om
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
from scipy.spatial.transform import Rotation as R

from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, dict_geo
from auxiliary_functions import verify_te
from mesh_main import mesh_files
#run_dir = '/home/HT/ge92sos/master_thesis_gabriel_haga'
#current_dir = os.getcwd()
#if current_dir != run_dir:
#    os.chdir(run_dir)
    
#from package_mesh.write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
#from package_mesh.dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, dict_geo
#from package_mesh.auxiliary_functions import verify_te
#from package_mesh.mesh_main import mesh_files

        
# =============================================================================
# Header of the optimization script
# First define the variables and conditions of the simulation
# =============================================================================
starting_time = dt.datetime.now().strftime("%Y-%m-%d__%H_%M_%S")
user_defined = {
        "comp_name" : "blade",
        "file_name" : "blade_input.h5",
        "u_inf" : "(/57, 0, 0/)",
        "P_inf" : "101325.0",
        "a_inf" : "340.0",
        "mu_inf" : "0.000018",
        "rho_inf" : "1.225",
        "rot_rate" : 62, # [rad/s]
        "inclination" : 5, # [deg]
        "n_blades" : 2, 
        "angle_step" : 5, # [deg]
        "n_rotations" : 4, # number of rotations
        "loads_dat_file_name" : "dat_loads",
        "box_length_x" : 3, # Normalized by the radius
        "box_length_y" : 3, # Normalized by the radius
        "box_length_z" : 3, # Normalized by the radius
#        "n_harmonic" : 2,
        "rotations_remove" : 3,
        "remove_data_end_index" : 10,
        "mean_thrust_0" : 5000, # N
        "vibration_index_0" : 10000,
        "total_radius" : 2.1,
        "offset_radial" : 0.2,
        "number_points_chord" : 20,
        "number_points_radial" : 10,
        "radial_section_pos" : [0, 0.5, 1],
        "number_optimal_designs" : 10,
        "results_dir_optimization" : os.path.join("/scratch/ge92sos/Results/03_Optimization",starting_time+"_optimization_results"),
#        "results_dir_log" : os.path.join("/home/HT/ge92sos/Results/03_Optimization",starting_time+"_optimization_results", _log"),
        "results_dir_solver" : os.path.join("/scratch/ge92sos/Results/03_Optimization",starting_time+"_optimization_results", "Solver"),
        "results_dir_post" : os.path.join("/scratch/ge92sos/Results/03_Optimization",  starting_time+"_optimization_results", "Post"),
        "results_dir_inputs" : os.path.join("/scratch/ge92sos/Results/03_Optimization", starting_time+"_optimization_results","Input_files"),
        }

bounds = {"chords" : [0.05, 0.6],
          "twists" : [-5*np.pi/180, 20*np.pi/180],
          "sweeps" : [-0.3, 0.3],
          "anhedral" : [0, 0.5],
          "camber" : {"min" : [[0, 0, 0],
                              [0, 0, 0],
                              [0, 0, 0]],
                     "max" : [[0.5, 0.7, 0.5],
                              [0.5, 0.7, 0.5], 
                              [0.5, 0.7, 0.5]]
                     },
          "thickness" : {"min" : [[0.4, 0.05, 0.05],
                                  [0.4, 0.05, 0.05],
                                  [0.4, 0.05, 0.05]],
                         "max" : [[1, 1, 0.7],
                                  [1, 1, 0.7], 
                                  [1, 1, 0.7]]
                         },
          "pos_mid_section" : [0.10, 0.90]
          }   
baseline_params = {
        "chords" : [0.2, 0.2, 0.2], 
        "twists" : [0*3.14/180, 0*3.14/180, 0*3.14/180],
        "sweeps" : [0, 0, 0],
        "anhedral" : [0, 0, 0],
        
        "camber" : [[0.41, 0.173541, 0.165304], 
                   [0.41, 0.173541, 0.165304],
                   [0.41, 0.173541, 0.165304]],
                            
        "thickness" : [[0.101112, 0.12269, 0.117306], 
                       [0.101112, 0.12269, 0.117306],
                       [0.101112, 0.12269, 0.117306]],
       }

all_dict = {"pre": dict_pre, 
            "solver" : dict_solver, 
            "post" : dict_post,
            "geom" : dict_geo,
            "ref" : dict_reference
            }
dict_types = ["pre", "solver", "post", "geom", "ref"]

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

update_user_defined()
# =============================================================================
# Organizational step: create folders, modify the dictionaries according to 
# user defined variables and also calculate auxiliar variables
# =============================================================================
for var in user_defined:
    if "results" in var:
        os.makedirs(user_defined[var])
        print(f"Created a folder for {var}: {user_defined[var]} \n")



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
    
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return
#    return user_defined
#def calculate_constraints(params):
#    weights_upper = params["airfoils_upper"]
#    weights_lower = params["airfoils_lower"]
#    
#    weight_upper_N = weights_upper[:,-1]
#    weight_lower_N = weights_lower[:,-1]
##    
##    print(weight_upper_N)
##    print(weight_lower_N)
##    print(np.arctan(weight_upper_N)*180/np.pi)
##    print(np.arctan(weight_lower_N)*180/np.pi)  
#    constraint_te = np.cos((np.arctan(weight_upper_N)+np.arctan(weight_lower_N)))
##    print(constraint_te)
#    camber = weights_upper - weights_lower
#    constraint_camber = int((camber<0).any())
#    return constraint_te, constraint_camber

def calculate_outputs(params):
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
    print("Starting new iteration")
    mesh_params = params
    mesh_params["number_points_chord"] = user_defined["number_points_chord"]
    mesh_params["number_points_radial"] = user_defined["number_points_radial"]
    mesh_params["total_radius"] = user_defined["total_radius"]
    mesh_params["offset_radial"] = user_defined["offset_radial"]
    mesh_params["radial_section_pos"] = [0, mesh_params["pos_mid_section"][0], 1]
#    mesh_params["airfoils_lower"] = -mesh_params["airfoils_lower"]
#    n_blades = user_defined["n_blades"]
    
    mesh_params["sweeps"] = np.concatenate(([0], mesh_params["sweeps"]))
    mesh_params["anhedral"] = np.concatenate(([0], mesh_params["anhedral"]))
#    harmonic_freq = n_blades*float(user_defined["rot_rate"])/(2*np.pi)
    
    current_time_fmt = dt.datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
    current_time = dt.datetime.now().strftime("%Y-%m-%d__%H_%M_%S")
#    solver_folder = os.path.join(user_defined["results_dir_solver"], current_time+"_solver")
    
    solver_folder = user_defined["results_dir_solver"]
    post_folder = user_defined["results_dir_post"]
    input_folder = os.path.join(user_defined["results_dir_inputs"], current_time+"_input")
# =============================================================================
#     Creating the folder to store the data
# =============================================================================
    if not(os.path.isdir(input_folder)):
        os.mkdir(input_folder)
    if not(os.path.isdir(solver_folder)):
        os.mkdir(solver_folder)
    if not(os.path.isdir(post_folder)):
        os.mkdir(post_folder)
    
# =============================================================================
#      Simulation part    
# =============================================================================
#    try:
    x ,mesh_grid, z = mesh_files(mesh_params, dict_geo["Mesh information"]["mesh_file"],
                                            input_folder)
#    except Exception as e:
#        print(f"Mesh error :{e}")
#        return None, None
    
#    if not(pass_test):
#        print("Bad defined mesh")
#        return None, None
    
    dict_solver["Data name information"]["basename"] = solver_folder+"/sim_res"
    dict_post["Data name information"]["data_basename"] = solver_folder+"/sim_res"
    dict_post["Data name information"]["basename"] = post_folder+"/post"

    modify_reference("reference", dict_reference, input_folder)
    write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo, input_folder)
    write_file_inputs("pre", dict_pre, input_folder)
    write_file_inputs("solver", dict_solver, input_folder)
    write_file_inputs("post", dict_post, input_folder)
    with open(input_folder+"/"+"log_file.txt", "a") as log_file:
        print("Writing the log_file with the parameters")
        log_file.write(f"\n Simulation ran in {current_time_fmt} \n")
        log_file.write("The design variables this simulation are: \n ")
        log_file.write(f"chord dist: {params['chords']}\n")
        log_file.write(f"twist dist: {params['twists']}\n")
        log_file.write(f"anhedral dist: {params['anhedral']}\n")
        log_file.write(f"sweeps dist: {params['sweeps']}\n")
        log_file.write(f"total radius: {params['total_radius']}\n")
        log_file.write(f"camber airfoil: {params['camber']}\n")
        log_file.write(f"thickness airfoil: {params['thickness']}\n")
        log_file.write(f"radial pos sections: {params['radial_section_pos']}\n")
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
    t0 = list(map(tryFloat, data[4].strip().split()))[0]
    t1 = list(map(tryFloat, data[5].strip().split()))[0]

    start_index = user_defined["remove_data_start_index"]
    end_index = user_defined["remove_data_end_index"]

    loads = np.zeros((len(data[start_index:-end_index]), 6))
    thrust = np.zeros((len(data[start_index:-end_index]),1))
    for index, line in enumerate(data[start_index:-end_index]):
        line_float = list(map(tryFloat, line.strip().split()))
        loads[index, :] = line_float[1:7]
        thrust = np.sqrt(loads[index, 1]**2+loads[index, 2]**2)
    
    mean_thrust = np.mean(thrust)
    n_harmonic_amplitude_fx = np.max(loads[:,0])-np.min(loads[:,0])
    n_harmonic_amplitude_fy = np.max(loads[:,1])-np.min(loads[:,1])
    n_harmonic_amplitude_fz = np.max(loads[:,2])-np.min(loads[:,2])
    n_harmonic_amplitude_mx = np.max(loads[:,3])-np.min(loads[:,3])
    n_harmonic_amplitude_my = np.max(loads[:,4])-np.min(loads[:,4])
    n_harmonic_amplitude_mz = np.max(loads[:,5])-np.min(loads[:,5])
    if np.isnan(mean_thrust):
        print("Something is wrong with the simulation")
        
        return None, None
#    fft_fx = 2*np.abs(fft((loads[:, 0]-np.mean(loads[:, 0]))/len(loads[:,0])))
#    fft_fy = 2*np.abs(fft((loads[:, 1]-np.mean(loads[:, 1]))/len(loads[:,0])))
#    fft_fz = 2*np.abs(fft((loads[:, 2]-np.mean(loads[:, 2]))/len(loads[:,0])))
#    fft_mx = 2*np.abs(fft((loads[:, 3]-np.mean(loads[:, 3]))/len(loads[:,0])))
#    fft_my = 2*np.abs(fft((loads[:, 4]-np.mean(loads[:, 4]))/len(loads[:,0])))
#    fft_mz = 2*np.abs(fft((loads[:, 5]-np.mean(loads[:, 5]))/len(loads[:,0])))
#    
#    freq_fft = fftfreq(fft_fx.size, d=t1-t0)
#    
#    index_peak_fx = find_peaks(fft_fx)[0]
#    index_peak_fy = find_peaks(fft_fy)[0]
#    index_peak_fz = find_peaks(fft_fz)[0]
#    index_peak_mx = find_peaks(fft_mx)[0]
#    index_peak_my = find_peaks(fft_my)[0]
#    index_peak_mz = find_peaks(fft_mz)[0]
#    
#    
#    peak_fx = fft_fx[index_peak_fx]
#    peak_fy = fft_fy[index_peak_fy]
#    peak_fz = fft_fz[index_peak_fz]
#    peak_mx = fft_mx[index_peak_mx]
#    peak_my = fft_my[index_peak_my]
#    peak_mz = fft_mz[index_peak_mz]
#    
#    freq_peak_fx = freq_fft[index_peak_fx]
#    freq_peak_fy = freq_fft[index_peak_fy]
#    freq_peak_fz = freq_fft[index_peak_fz]
#    freq_peak_mx = freq_fft[index_peak_mx]
#    freq_peak_my = freq_fft[index_peak_my]
#    freq_peak_mz = freq_fft[index_peak_mz]
#    
#    n_harmonic_amplitude_fx = peak_fx[np.argwhere(np.abs(freq_peak_fx-harmonic_freq)==np.min(np.abs(freq_peak_fx-harmonic_freq)))]
#    n_harmonic_amplitude_fy = peak_fy[np.argwhere(np.abs(freq_peak_fy-harmonic_freq)==np.min(np.abs(freq_peak_fy-harmonic_freq)))]
#    n_harmonic_amplitude_fz = peak_fz[np.argwhere(np.abs(freq_peak_fz-harmonic_freq)==np.min(np.abs(freq_peak_fz-harmonic_freq)))]
#    n_harmonic_amplitude_mx = peak_mx[np.argwhere(np.abs(freq_peak_mx-harmonic_freq)==np.min(np.abs(freq_peak_mx-harmonic_freq)))]
#    n_harmonic_amplitude_my = peak_my[np.argwhere(np.abs(freq_peak_my-harmonic_freq)==np.min(np.abs(freq_peak_my-harmonic_freq)))]
#    n_harmonic_amplitude_mz = peak_mz[np.argwhere(np.abs(freq_peak_mz-harmonic_freq)==np.min(np.abs(freq_peak_mz-harmonic_freq)))]
#    
    vibration_index = (np.sqrt(n_harmonic_amplitude_fx**2+
                               n_harmonic_amplitude_fy**2+
                               n_harmonic_amplitude_fz**2)
                    + 1/params["total_radius"]*np.sqrt(
                            n_harmonic_amplitude_mx**2+
                            n_harmonic_amplitude_my**2+
                            n_harmonic_amplitude_mz**2))
    vibration_index_normalized = vibration_index/user_defined['vibration_index_0']
    print(f"Vibration index: {vibration_index}")
    print(f"Vibration index normalized :{vibration_index_normalized}")
    print(f"Mean thrust: {mean_thrust}")
    with open(input_folder+"/"+"log_file.txt", "a") as log_file:
        log_file.write(f"Thrust : {mean_thrust} \n")
        log_file.write(f"Vibration index : {vibration_index} \n")
        log_file.write(f"Vibration index normalized :{vibration_index_normalized}")
    with open(user_defined["results_dir_optimization"]+"/"+"vibration_index_thrust.dat", "a") as output_file:
        output_file.write(f"{current_time} {vibration_index} {mean_thrust} \n")
        print("Saving the Thrust and Vibration")
        
    best_file =  open(user_defined["results_dir_optimization"]+"/"+"best_designs.dat", "r")
    best_file = best_file.read().splitlines(True)
    best_file = best_file[1:]
    if len(best_file) < user_defined["number_optimal_designs"]:
        with open(user_defined["results_dir_optimization"]+"/"+"best_designs.dat", "a") as best_file:
            best_file.write(f"{current_time} {vibration_index} {mean_thrust} \n")
    else:
        flag = False
        for index in range(len(best_file)):
            data = list(map(tryFloat, best_file[index].strip().split()))
            print(data)
            if vibration_index < data[1] and mean_thrust<user_defined["mean_thrust_0"] and not(flag):
                old_data = best_file[index]
                old_data_float = data
                with open(user_defined["results_dir_optimization"]+"/"+"best_designs.dat", "a") as best_file:
                    best_file.write(f"{current_time} {vibration_index} {mean_thrust} \n")
                flag = True
            elif flag and old_data_float[index][0] < data[index][0]:
                with open(user_defined["results_dir_optimization"]+"/"+"best_designs.dat", "a") as best_file:
                    best_file.write(old_data+ "\n")
        
    np.savetxt(f"{input_folder}/mesh_grid_chord.txt", mesh_grid[0])
    np.savetxt(f"{input_folder}/mesh_grid_radial.txt", mesh_grid[1])
    np.savetxt(f"{input_folder}/mesh_grid_height.txt", mesh_grid[2])
    
    return vibration_index_normalized, mean_thrust
    
class Blade(om.ExplicitComponent):
    
    def setup(self):
        for name in baseline_params:
            self.add_input(name, shape=np.shape(baseline_params[name]) , val = np.array(baseline_params[name]))
        self.add_input("pos_mid_section", val = 0.5)
 
#        self.add_output("constraint_te", val = np.array([0.71,0.71,0.71]))           
#        self.add_output("constraint_camber", val = 1)
        self.add_output("Vibration_index", val = 1)
        self.add_output("Thrust", val = 1)

        self.declare_partials(of='*', wrt='*', method ='fd')
    def compute(self, inputs, outputs):        
        
        params_mesh = dict()
        for name in baseline_params:
            params_mesh[name] = inputs[name]
        params_mesh["pos_mid_section"] = inputs["pos_mid_section"]

        outputs["Vibration_index"], outputs["Thrust"] = calculate_outputs(params_mesh)
        

if __name__ == "__main__":
    model = om.Group()
    model.add_subsystem('blade_opt', Blade())
    bits = dict()
    for index, name in enumerate(baseline_params):
        if name == "camber" or name == "thickness":
            model.add_design_var("blade_opt."+name, lower = bounds[name]["min"], 
                             upper = bounds[name]["max"])
            continue
        model.add_design_var("blade_opt."+name, lower = bounds[name][0], 
                             upper = bounds[name][1])
        
#    model.add_objective('blade_opt.Thrust', scaler=-1)
    model.add_objective('blade_opt.Vibration_index', scaler=1)

    prob = om.Problem()
    prob.model = model

    prob.driver = om.DifferentialEvolutionDriver()
    prob.driver.options['pop_size'] = 10
    prob.driver.options['max_gen'] = 30
    prob.driver.options["Pc"] = 0.9
    prob.driver.options["F"] = 0.8
#    prob.driver.options["run_parallel"] = True
#    prob.driver.options['multi_obj_weights'] = {'blade_opt.Thrust' : 0.2, 'blade_opt.Vibration_index': 0.8}
#    prob.model.add_constraint('blade_opt.constraint_te', lower= np.array([0.7,0.7,0.7]))
#    prob.model.add_constraint('blade_opt.constraint_camber', lower = 0.5, upper = 2)
    prob.model.add_constraint('blade_opt.Thrust', lower = 5500)
    prob.setup()  
#    for name, initial_value in baseline_params.items():
#        prob.set_val("blade_opt." + name, initial_value)
#      
    with open(user_defined["results_dir_optimization"]+"/"+"vibration_index_thrust.dat", "w") as output_file:
        output_file.write("Datetime Vibration_Index  Mean_Thrust \n")
    with open(user_defined["results_dir_optimization"]+"/"+"best_designs.dat", "w") as best_file:
        best_file.write("Datetime Vibration_Index  Mean_Thrust \n")
    prob.run_driver()
