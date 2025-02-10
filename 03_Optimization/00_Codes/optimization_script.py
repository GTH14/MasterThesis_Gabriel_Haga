import os
import datetime as dt
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import axes3d
import numpy as np
import openmdao.api as om
from write_file_inputs import write_file_inputs, modify_reference,interface, write_geom_file, add_user_variables
from dictionaries_definition import dict_pre, dict_solver, dict_post, dict_reference, dict_geo
from auxiliary_functions import verify_te
#from dictionaries_definition import *
from mesh_main import mesh_files

# =============================================================================
# Header of the optimization script
# First define the variables and conditions of the simulation
# =============================================================================
starting_time = dt.datetime.now().strftime("%Y-%m-%d %H_%M_%S")
user_defined = {
        "comp_name" : "blade",
        "file_name" : "blade_input.h5",
        "u_inf" : "(/57, 0, 0/)",
        "P_inf" : "101325.0",
        "a_inf" : "340.0",
        "mu_inf" : "0.000018",
        "rho_inf" : "1.225",
        "rot_rate" : "62",
        "inclination" : 5,
        "n_blades" : 4,
        "dt_timestep" : 0.0002778,
        "simulation_time" : 1.6,
        "loads_dat_file_name" : "post_dat_loads",
        "results_dir_solver" : os.path.join("/home/HT/ge92sos/Results/03_Optimization/solver_", starting_time),
        "results_dir_post" : os.path.join("/home/HT/ge92sos/Results/03_Optimization/post_", starting_time),
        "results_dir_optimization" : os.path.join("/home/HT/ge92sos/Results/03_Optimization/optimization_results", starting_time)
        }

param_definition = {"number_weights_per_sec_airfoil" : 4,
                    "number_sections" : 4,
                    "number_chord_coeffs" : 4,
                    "number_sweep_coeffs" : 4,
                    "number_twist_coeffs" : 4,
                    "number_anhedral_coeffs" : 4,
                    }
mesh_params_names = ["chords", "twists", "sweeps", "anhedral", "airfoils_upper",
                     "airfoils_lower", "number_points_chord", "number_points_radial",
                     "total_radius", "radial_section_pos", "offset_radial",
                     "pitch_angle"]

for var in user_defined:
    if "results" in var:
        os.makedirs(user_defined[var], exist_ok=True)
        print(f"Created a folder for {var}: {user_defined[var]}")
        
        
dict_pre, dict_solver, dict_post, dict_reference = add_user_variables(
        user_defined, dict_pre, dict_solver, dict_post, dict_reference)

def calculate_outputs(params):
    mesh_files(params, dict_geo["Mesh information"]["mesh_file"])

    modify_reference("./reference", dict_reference)
    write_geom_file(dict_pre["File names definition"]["geo_file"], dict_geo)
    write_file_inputs("pre", dict_pre)
    write_file_inputs("solver", dict_solver)
    write_file_inputs("post", dict_post)
    try:
        interface(options = "pre")
    except:
        thrust = -1
        vibrational_energy = 1
    return thrust, vibrational_energy


class Blade(om.ExplicitComponent):
    
    def setup(self):
        for sec in range(param_definition["number_sections"]):
            self.add_input(f"radial_section_pos_{sec}", val = 1)
            for index in range(param_definition["number_weights_per_sec_airfoil"]):
                self.add_input(f"weight_upper_{sec}_{index}", val = 1, 
                               desc = "Upper surface weight coefficient")
                self.add_input(f"weight_lower_{sec}_{index}", val = 1, 
                               desc = "Upper surface weight coefficient")
                
        for coeff_index in range(param_definition["number_chord_coeffs"]):
            self.add_input(f"weight_chord_dist_{coeff_index}", val = 1, 
                           desc = "Chord distribution weight coefficient")
            
        for coeff_index in range(param_definition["number_sweep_coeffs"]):
            self.add_input(f"weight_sweep_dist_{coeff_index}", val = 1, 
                           desc = "Sweep distribution weight coefficient")
            
        for coeff_index in range(param_definition["number_twist_coeffs"]):
            self.add_input(f"weight_twist_dist_{coeff_index}", val = 1, 
                           desc = "Twist distribution weight coefficient")
        
        for coeff_index in range(param_definition["number_anhedral_coeffs"]):
            self.add_input(f"weight_anhedral_dist_{coeff_index}", val = 1, 
                           desc = "Anhedral distribution weight coefficient")
        
        self.add_input("pitch_angle", val = 1)
        self.add_input("offset_radial", val = 1)
        self.add_input("total_radius", val = 1)
        self.add_input("number_points_chord", val = 25)
        self.add_input("number_points_radial", val = 25)
        
        self.add_output("Vibrational_energy", value = 1)
        self.add_output("Thrust", value = 1)
#        self.add_output("FoM", value = 0)
        
    def compute(self, inputs, outputs):        
# =============================================================================
#         Mesh parameters
# =============================================================================
        airfoil_upper = []
        airfoil_lower = []
        chord_coeffs = []
        sweep_coeffs = []
        twist_coeffs = []
        anhedral_coeffs = []
        radial_section_pos = []
        for sec in range(param_definition["number_sections"]):
            airfoil_upper_sec = []
            airfoil_lower_sec = []
            radial_section_pos.append(inputs[f"radial_section_pos_{sec}"])
            for index in range(param_definition["number_weights_per_sec_airfoil"]):
                airfoil_upper_sec.append(inputs[f"weight_upper_{sec}_{index}"])
                airfoil_lower_sec.append(inputs[f"weight_lower_{sec}_{index}"])
            airfoil_upper.append(airfoil_upper_sec)
            airfoil_lower.append(airfoil_lower_sec)
            
        for coeff_index in range(param_definition["number_chord_coeffs"]):
            chord_coeffs.append(inputs[f"weight_chord_dist_{coeff_index}"])
            
        for coeff_index in range(param_definition["number_sweep_coeffs"]):
            sweep_coeffs.append(inputs(f"weight_sweep_dist_{coeff_index}"))
            
        for coeff_index in range(param_definition["number_twist_coeffs"]):
            twist_coeffs.append(inputs(f"weight_twist_dist_{coeff_index}"))
        
        for coeff_index in range(param_definition["number_anhedral_coeffs"]):
            anhedral_coeffs.append(inputs(f"weight_anhedral_dist_{coeff_index}"))
        
        params_mesh = dict()
        params_mesh["chords"] = chord_coeffs
        params_mesh["sweeps"] = sweep_coeffs
        params_mesh["twist"] = twist_coeffs
        params_mesh["anhedral"] = anhedral_coeffs
        params_mesh["airfoils_upper"] = airfoil_upper
        params_mesh["airfoils_lower"] = airfoil_lower
        params_mesh["radial_section_pos"] = radial_section_pos
        
        params_mesh["pitch_angle"] = inputs["pitch_angle"]
        params_mesh["offset_radial"] = inputs["offset_radial"]
        params_mesh["total_radius"] = inputs["total_radius"]
        params_mesh["number_points_chord"] = inputs["number_points_chord"]
        params_mesh["number_points_radial"] = inputs["number_points_radial"]
        
        outputs["Thrust"], outputs["Vibrational_energy"] = calculate_outputs(params_mesh)
        
        