import os
import subprocess
import datetime as dt
#import time
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np
import openmdao.api as om
from scipy.signal import welch, periodogram, find_peaks
from scipy.fft import fft, fftfreq
from scipy.spatial.transform import Rotation as R

#from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, dict_geo
#from auxiliary_functions import verify_te
#from mesh_main import mesh_files
from optimization_propeller_blade import mesh_functions as mf
from optimization_propeller_blade import interface as interf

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
        "mean_thrust_0" : 3000, # N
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

bounds = {"chords" : [0.05, 0.7],
          "twists" : [-5*np.pi/180, 20*np.pi/180],
          "sweeps" : [-0.1, 0.4],
          "anhedral" : [0, 0.5],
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
          "pos_mid_section" : [0.10, 0.90]
          }   
baseline_params = {
        "chords" : [0.2, 0.2, 0.2], 
        "twists" : [0*3.14/180, 0*3.14/180, 0*3.14/180],
        "sweeps" : [0., 0., 0.],
        "anhedral" : [0., 0., 0.],
        
        "thickness" : [[0.41, 0.173541, 0.165304], 
                       [0.41, 0.173541, 0.165304],
                       [0.41, 0.173541, 0.165304]],
                            
        "camber" : [[0.1, 0.1, 0.1], 
                   [0.1, 0.1, 0.1],
                   [0.1, 0.1, 0.1]],
        "pos_mid_section" : 0.5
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
    
    user_defined["power_coeff_denominator"] = (rho*np.pi*radius**5*rot_rate**3)
    user_defined["thrust_coeff_denominator"] = (rho*np.pi*radius**4*rot_rate**2)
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
    
def set_axes_equal(ax):
    """
    Make axes of 3D plot have equal scale so that spheres appear as spheres,
    cubes as cubes, etc.

    Input
      ax: a matplotlib axis, e.g., as output from plt.gca().
    """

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

def sort_file_by_results(filename, save_filename):
    """
    Sorts the text file based on the results column.
    
    Args:
        filename (str): The name of the text file.
    """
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
    
    rms_forces = np.sqrt(mean_fx**2+mean_fy**2+mean_fz**2)
    rms_moments = np.sqrt(mean_mx**2+mean_my**2+mean_mz**2)
    if np.isnan(mean_power):
        print("Something is wrong with the simulation")
        
        return None, None
#    
    vibration_index = (np.sqrt((amplitude_fx)**2 + (amplitude_fy)**2 + 
                               (amplitude_fz)**2)/rms_forces
                    + 1/params["total_radius"]*np.sqrt((amplitude_mx)**2 +
                            (amplitude_my)**2 + (amplitude_mz)**2)/rms_moments)
    
    print(f"Vibration index: {vibration_index}")
    print(f"Thrust coefficient: {thrust_coeff}")
    print(f"Power coefficient: {power_coeff}")
    with open(input_folder+"/"+"log_file.txt", "a") as log_file:
        log_file.write(f"Vibration index : {vibration_index} \n")
        log_file.write(f"Thrust coefficient: {thrust_coeff} \n")
        log_file.write(f"Power coefficient: {power_coeff} \n")
        
    with open(user_defined["results_dir_optimization"]+"/"+"results.dat", "a") as output_file:
        output_file.write(f"{current_time} {vibration_index} {power_coeff} {thrust_coeff} \n")
        print("Saving the Vibration Index, Power Coeff and Thrust Coeff\n")
            
    np.savetxt(f"{input_folder}/mesh_grid_chord.txt", mesh_grid[0])
    np.savetxt(f"{input_folder}/mesh_grid_radial.txt", mesh_grid[1])
    np.savetxt(f"{input_folder}/mesh_grid_height.txt", mesh_grid[2])
    
    return vibration_index, power_coeff

class Blade(om.ExplicitComponent):
    
    def setup(self):
        for name in baseline_params:
#            if name == "chords":
#                self.add_input("root_chord", val = 0.3)
#                continue
            self.add_input(name, val = np.array(baseline_params[name]))
#        self.add_input("pos_mid_section", val = 0.5)
 
        self.add_output("Vibration_index", val = 1)
        self.add_output("Power_coeff", val = 1)
    def setup_partials(self):
        self.declare_partials(of='*', wrt="*", method='fd', step = 0.0001)
#        self.declare_partials(of='*', wrt="twists", method='fd', step = 0.0005)
#        for name, bound in bounds.items():
#            if name == "camber" or name == "thickness":
#                param_step = (max(bound["max"][1]) - min(bound["min"][0]))/10
#                self.declare_partials(of='*', wrt=name, method ='fd', step = param_step)
#                continue
#            param_step = (bound[1] - bound[0])/10
#            self.declare_partials(of='*', wrt=name, method ='fd', step = param_step)
    def compute(self, inputs, outputs):        
        
        params_mesh = dict()
        for name in baseline_params:
            params_mesh[name] = inputs[name]
#        params_mesh["pos_mid_section"] = inputs["pos_mid_section"]

        outputs["Vibration_index"], outputs["Power_coeff"] = calculate_outputs(params_mesh)
        

if __name__ == "__main__":
#    model.add_objective('blade_opt.Thrust', scaler = -1)
#    model.add_constraint('blade_opt.Thrust', lower = 1)

    prob = om.Problem()
    model = prob.model
    model.add_subsystem('blade_opt', Blade())
#    bits = dict()
    for index, name in enumerate(baseline_params):
        if name == "camber" or name == "thickness":
            model.add_design_var("blade_opt."+name, lower = bounds[name]["min"], 
                             upper = bounds[name]["max"])
            continue
        elif name == "anhedral" or name == "pos_mid_section":
            continue
        model.add_design_var("blade_opt."+name, lower = bounds[name][0], 
                             upper = bounds[name][1])
#    model.add_design_var("blade_opt.chords", lower = 0.05,
#                             upper = 1)
#    model.add_design_var("blade_opt.twists", lower = bounds["twists"][0],
#                             upper = bounds["twists"][1])
#    prob.driver = om.ScipyOptimizeDriver()
    prob.driver = om.DifferentialEvolutionDriver()
    prob.driver.options['pop_size'] = 250
    prob.driver.options['max_gen'] = 50
    prob.driver.options["Pc"] = 0.9
    prob.driver.options["F"] = 0.8
    prob.driver.options['penalty_parameter'] = 3.
    prob.driver.options['penalty_exponent'] = 1.
    prob.model.add_objective('blade_opt.Vibration_index', scaler = 1)
    prob.model.add_constraint('blade_opt.Power_coeff', upper = 0.014)
    
    prob.setup()  
#      
    with open(user_defined["results_dir_optimization"]+"/"+"results.dat", "w") as output_file:
        output_file.write("Datetime Vibration_Index  Power_coeff Thrust_coeff\n")
    for name, initial_value in baseline_params.items():
        if name == "anhedral" or name == "pos_mid_sectuion":
            prob.set_val("blade_opt." + name, initial_value)
    prob.run_driver()
