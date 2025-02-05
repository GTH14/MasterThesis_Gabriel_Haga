import openmdao.api as om
import numpy as np
from dictionaries_definition import mesh_params
class Blade(om.ExplicitComponent):
    
    def setup(self):
        for name in mesh_params:
            self.add_input(name, val = mesh_params[name])
            
        self.add_output("Cq", value = 0)
        self.add_output("FoM", value = 0)
        
    def compute(self, inputs, outputs):
        u_inf = inputs["u_inf"]
        