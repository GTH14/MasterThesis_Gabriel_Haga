import random
import os
import subprocess
import datetime as dt
import numpy as np
import pickle

#import time
from deap import base
from deap import creator
from deap import tools
from deap import algorithms
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
from scipy.spatial.transform import Rotation as R
from math import factorial

from optimization_propeller_blade import mesh_functions as mfun
from optimization_propeller_blade import interface_functions as interf
from optimization_propeller_blade import analysis_functions as afun

#from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, dict_geo
#from auxiliary_functions import verify_te
#from mesh_main import mesh_files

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
        "vibration_index_0" : 11000,
        "curve_fit_method" : "bspline",
        
        # Geometric parameters
        "total_radius" : 2.1,
        "offset_radial" : 0.2,
        "number_points_chord" : 20,
        "number_points_radial" : 13,
        "radial_section_pos" : [0, 0.5, 1],
        "number_optimal_designs" : 10,
        "root_chord" : 0.4, # [m]
        
        # Optimization parameters
        "Num_Generations" : 40, 
        "Pop_Size" : 330,
        "Crossover_Prob" : 1, # Probability of crossover happen
        "Mutation_Prob" : 0.3, # Probability of mutation happen
        
        # Folders to save simulation files
        "results_dir_optimization" : os.path.join("/scratch/ge92sos/Results/03_Optimization/Trial_bspline_multi_ch5tw4sw4anh4lim_airfoil3",starting_time+"_optimization_results"),
#        "results_dir_log" : os.path.join("/home/HT/ge92sos/Results/03_Optimization",starting_time+"_optimization_results", _log"),
        "results_dir_solver" : os.path.join("/scratch/ge92sos/Results/03_Optimization/Trial_bspline_multi_ch5tw4sw4anh4lim_airfoil3",starting_time+"_optimization_results", "Solver"),
        "results_dir_post" : os.path.join("/scratch/ge92sos/Results/03_Optimization/Trial_bspline_multi_ch5tw4sw4anh4lim_airfoil3",  starting_time+"_optimization_results", "Post"),
        "results_dir_inputs" : os.path.join("/scratch/ge92sos/Results/03_Optimization/Trial_bspline_multi_ch5tw4sw4anh4lim_airfoil3", starting_time+"_optimization_results","Input_files"),
        }

# =============================================================================
# Definition of the bounds
# =============================================================================
bounds = {"chords" : {"min" : np.array([0.05, 0.05, 0.05, 0.05]),
                     "max" : np.array([0.7, 0.7, 0.7, 0.05])
                         },

          "twists" : {"min" : np.array([-5*np.pi/180, -5*np.pi/180, -5*np.pi/180, -5*np.pi/180]),
                      "max" : np.array([20*np.pi/180, 20*np.pi/180, 20*np.pi/180, 20*np.pi/180])
                      },
          
          "sweeps" : {"min" : np.array([-0.4, -0.4, -0.4, -0.4]),
                      "max" : np.array([0.4, 0.4, 0.4, 0.4])
                      },
          
        #   "anhedral" : {"min" : np.array([-5*np.pi/180, -10*np.pi/180, -20*np.pi/180, -20*np.pi/180]),
        #                 "max" : np.array([5*np.pi/180, 10*np.pi/180, 20*np.pi/180, 20*np.pi/180])
        #                 },
          
          "camber" : {"min" : np.array([[0., 0., 0.],
                              [0., 0., 0.],
                              [0., 0., 0.]]),
                      "max" : np.array([[0.5, 0.7, 0.5],
                              [0.5, 0.7, 0.5], 
                              [0.5, 0.7, 0.5]])
                         },
          "thickness" : {"min" : np.array([[0.4, 0.05, 0.05],
                                  [0.4, 0.05, 0.05],
                                  [0.4, 0.05, 0.05]]),
                         "max" : np.array([[1, 1, 0.7],
                                  [1., 1., 0.7], 
                                  [1., 1., 0.7]])
                         },
#          "pos_mid_section" : {"min" : np.array(0.1),
#                               "max" : np.array(0.9),
#                               },
              
          }   
baseline_params = {
        "chords" : np.array([0.2, 0.2, 0.2, 0.2]), 
        "twists" : np.array([0*3.14/180, 0*3.14/180, 0*3.14/180, 0*3.14/180]),
        "sweeps" : np.array([0., 0., 0., 0]),
        "anhedral" : np.array([0., 0., 0., 0]),
        
        "thickness" :np.array( [[0.41, 0.173541, 0.165304], 
                       [0.41, 0.173541, 0.165304],
                       [0.41, 0.173541, 0.165304]]),
                            
        "camber" : np.array([[0.1, 0.1, 0.1], 
                   [0.1, 0.1, 0.1],
                   [0.1, 0.1, 0.1]]),
        "pos_mid_section" : np.array(0.5)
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
    
    rho = float(user_defined["rho_inf"])
    radius = user_defined["total_radius"]+user_defined["offset_radial"]
    rot_rate = user_defined["rot_rate"]
    
    user_defined["thrust_coeff_denominator"] = (1/2*rho*np.pi*radius**4*rot_rate**2)
    user_defined["power_coeff_denominator"] = (1/2*rho*np.pi*radius**5*rot_rate**3)
    print(user_defined["thrust_coeff_denominator"])
update_user_defined()
# =============================================================================
# Organizational step: create folders, modify the dictionaries according to 
# user defined variables and also calculate auxiliar variables
# =============================================================================
for var in user_defined:
    if "results" in var:
        os.makedirs(user_defined[var])
        print(f"Created a folder for {var}: {user_defined[var]} \n")


# =============================================================================
# Modification on the dictionaries used for the input files 
# =============================================================================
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
# =============================================================================
#     Returns either the float(text) or text itself.
# =============================================================================
    try:
        return float(text)
    except:
        return
    
def set_axes_equal(ax):
# =============================================================================
#     
#     Make axes of 3D plot have equal scale so that spheres appear as spheres,
#     cubes as cubes, etc.
# 
#     Input
#       ax: a matplotlib axis, e.g., as output from plt.gca().
#     
# =============================================================================

    x_limits = ax.get_xlim3d()
    y_limits = ax.get_ylim3d()
    z_limits = ax.get_zlim3d()

    x_range = abs(x_limits[1] - x_limits[0])
    x_middle = np.mean(x_limits)
    y_range = abs(y_limits[1] - y_limits[0])
    y_middle = np.mean(y_limits)
    z_range = abs(z_limits[1] - z_limits[0])
    z_middle = np.mean(z_limits)

    # The plot bounding box is a sphere in the sense of the infinity
    # norm, hence I call half the max range the plot radius.
    plot_radius = 0.5*max([x_range, y_range, z_range])

    ax.set_xlim3d([x_middle - plot_radius, x_middle + plot_radius])
    ax.set_ylim3d([y_middle - plot_radius, y_middle + plot_radius])
    ax.set_zlim3d([z_middle - plot_radius, z_middle + plot_radius])
    
def sort_file_by_results(filename, save_filename):
# =============================================================================
#     
#     Sorts the text file based on the results column.
#     
#     Args:
#         filename (str): The name of the text file.
#     
# =============================================================================
    try:
        # Read existing data from file
        with open(filename, 'r') as file:
            lines = file.readlines()
            lines = [tuple(line.strip().split(' ', 2)) for line in lines]
            lines_wo_header = lines[1:]
    except FileNotFoundError:
        print("File not found.")
        return
    
    # Sort based on the result column
    lines_wo_header.sort(key=lambda x: x[1])
    if len(lines_wo_header) > user_defined["number_optimal_designs"]:
        lines_wo_header = lines_wo_header[:user_defined["number_optimal_designs"]]
    lines = [lines[0]]+ lines_wo_header
    # Write back to file
    with open(save_filename, 'w') as file:
        file.write('\n'.join([f"{dt} {res} {thrust}" for dt, res, thrust in lines]) + '\n') 
    
def evaluate_func(individual, ngen):
# =============================================================================
#     Evaluate function: reshape the individual attributes to define the mesh 
#    parameters
# =============================================================================
    global baseline_params
    global bounds
    global user_defined
    
    mesh_params = dict()
    old_index = 0
    mesh_params["type_radial_dist"] = user_defined["curve_fit_method"]
    for index, name in enumerate(bounds):
        dim = bounds[name]['max'].shape
        length = bounds[name]['max'].size
        mesh_params[name] = np.reshape(individual[old_index:old_index+length], dim)
        old_index += length
    vibe_index, thrust_coeff = output_func(mesh_params, ngen)
    if thrust_coeff is None:
        return [vibe_index, thrust_coeff]
    elif thrust_coeff > 0.015:
        return [vibe_index, thrust_coeff]
    else:
        return [100, 0]
def output_func(params, ngen):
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
#    print("Starting new iteration \n")1456
    mesh_params = params
    mesh_params["number_points_chord"] = user_defined["number_points_chord"]
    mesh_params["number_points_radial"] = user_defined["number_points_radial"]
    mesh_params["total_radius"] = user_defined["total_radius"]
    mesh_params["offset_radial"] = user_defined["offset_radial"]
    mesh_params["radial_section_pos"] = [0, baseline_params["pos_mid_section"], 1]
    
    root_chord = user_defined["root_chord"]
    mesh_params["sweeps"] = np.concatenate(([0], mesh_params["sweeps"]))
    mesh_params["anhedral"] = np.concatenate(([0], baseline_params["anhedral"]))
    mesh_params["chords"] = np.concatenate(([root_chord], mesh_params["chords"]))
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
    x ,mesh_grid, z = mfun.mesh_files_thick_camber_coeffs(mesh_params, dict_geo["Mesh information"]["mesh_file"],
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
    afun.save_vars(os.path.join(input_folder,"geom_variables"), 'mesh_params')
    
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
#    thrust_transformed = np.zeros((len(data[start_index:-end_index]),1))
    torque = np.zeros((len(data[start_index:-end_index]),1))
    
#    inclination = user_defined["inclination"]*np.pi/180
    for index, line in enumerate(data[start_index:-end_index]):
        line_float = list(map(tryFloat, line.strip().split()))
        loads[index, :] = line_float[1:7]
        thrust[index] = loads[index, 2]
#        thrust_transformed[index] = loads[index, 0]*np.sin(inclination) + loads[index, 2]*np.cos(inclination)
        torque[index] = loads[index, 5]
    
    mean_thrust = np.mean(thrust)
    
#    mean_thrust_transformed = np.mean(thrust_transformed)
    
    power = -rot_rate*torque
    
    mean_power = np.mean(power)
    
    power_coeff = mean_power/user_defined["power_coeff_denominator"]
    
    thrust_coeff = mean_thrust/user_defined["thrust_coeff_denominator"]
    
    amplitude_fx = np.max(loads[:,0])-np.min(loads[:,0])
    amplitude_fy = np.max(loads[:,1])-np.min(loads[:,1])
    amplitude_fz = np.max(loads[:,2])-np.min(loads[:,2])
    amplitude_mx = np.max(loads[:,3])-np.min(loads[:,3])
    amplitude_my = np.max(loads[:,4])-np.min(loads[:,4])
    amplitude_mz = np.max(loads[:,5])-np.min(loads[:,5])
    
#    mean_fx = np.mean(loads[:,0])
#    mean_fy = np.mean(loads[:,1])
#    mean_fz = np.mean(loads[:,2])
#    mean_mx = np.mean(loads[:,3])
#    mean_my = np.mean(loads[:,4])
#    mean_mz = np.mean(loads[:,5])
#    
#    rms_forces = np.sqrt(mean_fx**2+mean_fy**2+mean_fz**2)
#    rms_moments = np.sqrt(mean_mx**2+mean_my**2+mean_mz**2)
    if np.isnan(thrust_coeff):
        print("Something is wrong with the simulation")
        
        return None, None
#    
    vibration_index = (np.sqrt((amplitude_fx)**2 + (amplitude_fy)**2 + 
                               (amplitude_fz)**2)
                    + 1/params["total_radius"]*np.sqrt((amplitude_mx)**2 +
                            (amplitude_my)**2 + (amplitude_mz)**2))/user_defined["vibration_index_0"]
    
    print(f"Vibration index: {vibration_index}")
    print(f"Thrust coefficient: {thrust_coeff}")
    print(f"Power coefficient: {power_coeff}")
    print(f"\nThrust: {mean_thrust}")
#    print(f"\nThrust transformed: {mean_thrust_transformed}")
    with open(input_folder+"/"+"log_file.txt", "a") as log_file:
        log_file.write(f"Vibration index : {vibration_index} \n")
        log_file.write(f"Power coefficient: {power_coeff}")
        log_file.write(f"Thrust coefficient: {thrust_coeff} \n")

    with open(user_defined["results_dir_optimization"]+"/"+"results.dat", "a") as output_file:
        output_file.write(f"{current_time} {vibration_index} {power_coeff} {thrust_coeff}\n")
        print("Saving the Vibration Index, Power Coeff and Thrust Coeff\n")
            
    np.savetxt(f"{input_folder}/mesh_grid_chord.txt", mesh_grid[0])
    np.savetxt(f"{input_folder}/mesh_grid_radial.txt", mesh_grid[1])
    np.savetxt(f"{input_folder}/mesh_grid_height.txt", mesh_grid[2])

    return vibration_index, thrust_coeff

def random_uniform_airfoils(min_bounds, max_bounds):
    min_bounds_reshaped = np.reshape(min_bounds, (min_bounds.size,))
    max_bounds_reshaped = np.reshape(max_bounds, (max_bounds.size,))
    attr_list = []
    for min_value, max_value in zip(min_bounds_reshaped, max_bounds_reshaped):    
        attr_list.append(random.uniform(min_value, max_value))
   
    attr_list = np.array(attr_list)
    attr_final = np.reshape(attr_list, (len(min_bounds), len(min_bounds[0,:])))
    
    return attr_final

def random_uniform_radial_dist(min_bounds, max_bounds):
    attr_list = []
    for min_value, max_value in zip(min_bounds, max_bounds):    
        attr_list.append(random.uniform(min_value, max_value))
        
    return attr_list            

def bounds_tolist(bounds_def):
    bounds_min = []
    bounds_max = []
    
    for name in bounds_def:
        bound_min_reshaped = np.reshape(bounds_def[name]["min"], (bounds_def[name]["min"].size, 1))
        bound_max_reshaped = np.reshape(bounds_def[name]["max"], (bounds_def[name]["max"].size, 1))
        for index in range(len(bound_min_reshaped)):
            bounds_min.append(bound_min_reshaped[index][0])
            bounds_max.append(bound_max_reshaped[index][0])
    return bounds_min, bounds_max

def random_uniform_bounded(bounds_min, bounds_max):
    results = []
    for index in range(len(bounds_min)):
        results.append(random.uniform(bounds_min[index], bounds_max[index]))
    return results


if __name__ == "__main__":
    
    NOBJ = 2
    P = 33
    H = factorial(NOBJ + P - 1) / (factorial(P) * factorial(NOBJ - 1))
    MU = user_defined["Pop_Size"]
    NGEN = user_defined["Num_Generations"]
    CXPB = user_defined["Crossover_Prob"]
    MUTPB = user_defined["Mutation_Prob"]
    
    ref_points = tools.uniform_reference_points(NOBJ, P)
    MU
    creator.create("FitnessSingle", base.Fitness, weights=(-1.0, 0.5))
    creator.create("Individual", list, fitness=creator.FitnessSingle)
    
    bounds_min, bounds_max = bounds_tolist(bounds)
#    print(bounds_min)
#    print(bounds_max)
# =============================================================================
#     Create individual with the design variables as attributes
# =============================================================================
    toolbox = base.Toolbox()
#     
    toolbox.register("attr_design_var", random_uniform_bounded, bounds_min, bounds_max)
    toolbox.register("individual", tools.initIterate, creator.Individual, toolbox.attr_design_var)
    
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)
    
    toolbox.register("evaluate", evaluate_func)
    toolbox.register("mate", tools.cxUniform, indpb = CXPB)
    toolbox.register("mutate", tools.mutPolynomialBounded, low = bounds_min, up = bounds_max, eta = 5.0, indpb = 0.4)
    # toolbox.register("select", tools.selTournament, tournsize = int(np.ceil(MU/4)))
    toolbox.register("select", tools.selNSGA3, ref_points=ref_points)
    
    with open(user_defined["results_dir_optimization"]+"/"+"results.dat", "w") as output_file:
        output_file.write(f"Datetime Vibration_index Power_coeff Thrust_coeff\n")
        print("Creating the Thrust and Vibration file \n")
    def main(seed=None):
        random.seed(seed)
        stats = tools.Statistics(lambda ind: ind.fitness.values)
        stats.register("avg", np.mean, axis=0)
        stats.register("std", np.std, axis=0)
        stats.register("min", np.min, axis=0)
        stats.register("max", np.max, axis=0)
        pop = toolbox.population(n=MU)
        logbook = tools.Logbook()
        logbook.header = "gen", "evals", "std", "min", "avg", "max"
        # Evaluate the individuals with an invalid fitness
        invalid_ind = [ind for ind in pop if not ind.fitness.valid]
        fitnesses = []
        gen_init = 0
        print("------------------------------------------------------------\n")
        print(f"--------------- STARTING GENERATION 0 ----------------------\n")
        print("------------------------------------------------------------\n")
        iter_counter = 0
        for ind in invalid_ind:
            print("------------------------------------------------------------\n")
            print(f"--------------- ITERATION INDIVIDUAL {iter_counter} - GEN 0 ---------------------\n")
            print("------------------------------------------------------------\n")
            fitnesses.append(toolbox.evaluate(ind, gen_init))
            iter_counter += 1
        
        for ind, fit in zip(invalid_ind, fitnesses):
            ind.fitness.values = fit
    
        # Compile statistics about the population
        record = stats.compile(pop)
        logbook.record(gen=0, evals=len(invalid_ind), **record)
#        print(logbook.stream)
    
        # Begin the generational process
        for gen in range(1, NGEN):
            print("------------------------------------------------------------\n")
            print(f"--------------- STARTING GENERATION {gen} ---------------------\n")
            print("------------------------------------------------------------\n")
            offspring = algorithms.varAnd(pop, toolbox, CXPB, MUTPB)
    
            # Evaluate the individuals with an invalid fitness
            invalid_ind = [ind for ind in offspring if not ind.fitness.valid]
            iter_counter = 0
            for ind in invalid_ind:
                print("------------------------------------------------------------\n")
                print(f"--------------- ITERATION INDIVIDUAL {iter_counter} - GEN {gen}------------------\n")
                print("------------------------------------------------------------\n")
                fitnesses.append(toolbox.evaluate(ind, gen))
                iter_counter += 1
            for ind, fit in zip(invalid_ind, fitnesses):
                ind.fitness.values = fit
    
            # Select the next generation population from parents and offspring
            pop = toolbox.select(pop + offspring, MU)
    
            # Compile statistics about the new population
            record = stats.compile(pop)
            logbook.record(gen=gen, evals=len(invalid_ind))
        with open(os.path.join(user_defined["results_dir_optimization"],"logbookfile.pkl"), "wb") as logbook_file:
            pickle.dump(logbook, logbook_file)
            
            
    main(seed = 6)
