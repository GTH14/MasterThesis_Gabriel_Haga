import openmdao.api as om
import numpy as np
from mesh_main import mesh_files
#from dictionaries_definition import mesh_params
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
        
        self.add_output("Thrust", value = 1)
        self.add_output("Vibrational_Energy", value = 1)
#        self.add_output("FoM", value = 0)
        
    def compute(self, inputs, outputs):
        airfoil_upper = []
        airfoil_lower = []
        chord_coeffs = []
        sweep_coeffs = []
        twist_coeffs = []
        anhedral_coeffs = []
        for sec in range(param_definition["number_sections"]):
            airfoil_upper_sec = []
            airfoil_lower_sec = []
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
        
        mesh_files(params_mesh)
        
        
        