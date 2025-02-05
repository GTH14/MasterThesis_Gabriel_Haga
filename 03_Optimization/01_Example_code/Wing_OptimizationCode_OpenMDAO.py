import openmdao.api as om
import openvsp as vsp # type: ignore
import datetime as dt
import subprocess
import os
import shutil

starting_time = dt.datetime.now().strftime("%Y-%m-%d %H_%M_%S")

# Define the paths of the users of the code. The code will be used by two users, Hedi and Denis. The paths are different for each user.
users = {
    "Hedi": {
        "baseline_flighstream_setup": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\Baseline_Wing_Setup.fsm",
        "flighstream_resulsts": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\flightstream_results.txt",
        "flighstream_script_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\Flightstream_Script.txt",
        "results_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\flightstream_results.txt",
        "flightstream_exe_path": "C:\\Users\\Hedi Abdellah\\Downloads\\FlightStream_24.1_Windows_x64\\FlightStream_24.1_Windows_x64\\Flightstream.exe",
        "log_file_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\optimization_log.txt",
        "root_mid_airfoil_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\Airfoils\\naca653218-il.dat",
        "tip_airfoil_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\Airfoils\\NACA64(1)-212.dat",
        "p3d_folder": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\P3Ds", starting_time),
        "stp_folder": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\STPs", starting_time),
        "vsp3_folder": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\VSP3s", starting_time),
        "p3d_baseline": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\P3Ds", starting_time, "baseline_wing.p3d"),
        "stp_baseline": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\STPs", starting_time, "baseline_wing.stp"),
        "vsp3_baseline": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Wing Optimization OpenMDAO\\VSP3s", starting_time, "baseline_wing.vsp3"),
        "p3d_filename": "",
        "stp_filename": "",
        "vsp3_filename": "",
    }
}

bounds = {
    'root_chord1': (2.5, 2.72),
    'tip_chord2': (0.75, 0.91),
    'span2': (3.5, 5.5),
    'sweep2': (0.0, 10.0),
    'twist2': (-2.5, -1.5),
    'dihedral2': (-1.1, 0.0)
}

# Defining the baseline case's parameters.
baseline_params = {
    'root_chord1': 2.719,
    'tip_chord2': 0.81,
    'span2': 4.835,
    'sweep2': 0.0,
    'twist2': -2.19,
    'dihedral2': 0.0
}      

# Always start with the baseline case first.
baseline_case = True
baseline_cl_cd = None
best_cl_cd = None

# Please change the username accordingly.
username = "Hedi"

user = users[username]

# Create a folder inside P3Ds folder with the starting time as a name
for folder, name in zip(
    [user["p3d_folder"], user["stp_folder"], user["vsp3_folder"]],
    ["P3Ds", "STPs", "VSP3s"]
):
    os.makedirs(folder, exist_ok=True)
    print(f"Created a folder for {name}: {folder}")

# Print the baseline file paths for verification
print("Baseline file paths:")
print(f"P3D Baseline: {user['p3d_baseline']}")
print(f"STP Baseline: {user['stp_baseline']}")
print(f"VSP3 Baseline: {user['vsp3_baseline']}")

#Reads Flightstream Script, gets output STL from compute_fuselage_model, exports a .txt with data, reads the file and extract the Cd.

def run_flightstream(p3d_file_path, wing_surface_area):
    # Paths to the FlightStream script and results
    flightstream_script_path = user["flighstream_script_path"]
    results_path = user["results_path"]
    flightstream_exe_path = user["flightstream_exe_path"]

    try:
        with open(flightstream_script_path, "r") as file:
            flightstream_base_script_lines = file.readlines()
    except Exception as e:
        print(f"Error reading the base script file: {e}")
        return None, None
    
    flightstream_base_script_lines[5] = user["baseline_flighstream_setup"] + "\n"
    flightstream_base_script_lines[68] = user["flighstream_resulsts"] + "\n"

    try:
        with open(flightstream_script_path, "w") as file:
            file.writelines(flightstream_base_script_lines)
    except Exception as e:
        print(f"Error writing the base script file: {e}")
        return None, None
    
    # Create a unique path for the modified FlightStream script to avoid overwriting
    modified_script_path = flightstream_script_path.replace("Flightstream_Script.txt", "Flightstream_Script_Modified.txt")

    # Copy the template script to a new file
    try:
        shutil.copy(flightstream_script_path, modified_script_path)
        #print(f"Successfully created a copy of the script file: {modified_script_path}")
    except Exception as e:
        print(f"Error copying the script file: {e}")
        return None, None

    # Read the copied FlightStream script
    try:
        with open(modified_script_path, "r") as file:
            script_content = file.read()
    except Exception as e:
        print(f"Error reading the script file: {e}")
        return None, None
    
    # Replace placeholders with actual surface area and STL file path
    #print("Replacing placeholders")
    script_content = script_content.replace("{p3d_file_path}", p3d_file_path)
    script_content = script_content.replace("{surface_area}", str(wing_surface_area))
    # Debug: Print script content to verify replacements
    #print("Updated script content:\n", script_content)
    
    # Write the updated script to the new script file
    try:
        with open(modified_script_path, "w") as file:
            file.write(script_content)
        #print(f"Successfully wrote to the modified script file: {modified_script_path}")
    except Exception as e:
        print(f"Error writing to the modified script file: {e}")
        return None, None
    
    try:
        # Run the FlightStream script using FlightStream executable
        subprocess.run([flightstream_exe_path, "-script", modified_script_path], check=True)
    
        # Read the results from FlightStream
        with open(results_path, "r") as file:
            lines = file.readlines()
            for line in lines:
                if "Total," in line:
                    data = line.split(',')
                    cl = float(data[4])  # Extracting Cl from the results
                    cd = float(data[5]) + float(data[6])  # Summing CDi and CDo for total drag coefficient
                    break
        #print(f"FlightStream results - Cd: {cd}")

    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None

    return cl, cd

#Calculates the surface area of the wing 
def calculate_wing_area(root_chord1, tip_chord2, span2):
    # Simple trapezoidal area calculation for a tapered wing
    surface_area = (2.2*(2.7 + root_chord1)/2 + span2 * (2.7 + tip_chord2)/2) *2
    return surface_area 

def compute_wing_model(params):
    global baseline_case
    global baseline_cl_cd
    global best_cl_cd

    # Extract inputs
    root_chord1, tip_chord2, span2, sweep2, twist2, dihedral2 = params
    # Initialize OpenVSP
    vsp.ClearVSPModel()
    
    # Create a new wing
    wing_id = vsp.AddGeom("WING")

    # Symmetry XZ
    SYM_XZ = 2
    vsp.SetParmVal(wing_id, "Sym_Planar_Flag", "Sym", SYM_XZ)
    
    # Insert a couple more sections
    vsp.InsertXSec(wing_id, 1, vsp.XS_SIX_SERIES)
    vsp.InsertXSec(wing_id, 2, vsp.XS_SIX_SERIES)
    
    # Cut the original section
    vsp.CutXSec(wing_id, 1)
    
    # Change driver group
    vsp.SetDriverGroup(wing_id, 1, vsp.SPAN_WSECT_DRIVER, vsp.ROOTC_WSECT_DRIVER, vsp.TIPC_WSECT_DRIVER)

    # Tessalation in span direction
    vsp.SetParmVal(vsp.GetParm(wing_id, "Tess_W", "Shape"), 101)
    vsp.SetParmVal(vsp.GetParm(wing_id, "LECluster", "WingGeom"), 0.04)
    vsp.SetParmVal(vsp.GetParm(wing_id, "TECluster", "WingGeom"), 0.09)
    
    # Change parameters for the 1st section
    vsp.SetParmVal(wing_id, "Root_Chord", "XSec_1", root_chord1)
    vsp.SetParmVal(wing_id, "Tip_Chord", "XSec_1", 2.7)
    vsp.SetParmVal(wing_id, "Span", "XSec_1", 2.2)
    vsp.SetParmVal(wing_id, "Sweep", "XSec_1", 0)
    vsp.SetParmVal(wing_id, "Twist", "XSec_1", -0.05)
    vsp.SetParmVal(wing_id, "SectTess_U", "XSec_1", 46)   # Number of tessellated curves
    
    # Update the model after changing the first section
    vsp.Update()
    
    # Change parameters for the 2nd section
    vsp.SetParmVal(wing_id, "Span", "XSec_2", span2)
    vsp.SetParmVal(wing_id, "Tip_Chord", "XSec_2", tip_chord2)
    vsp.SetParmVal(wing_id, "Sweep", "XSec_2", sweep2)
    vsp.SetParmVal(wing_id, "Twist", "XSec_2", twist2)
    vsp.SetParmVal(wing_id, "Dihedral", "XSec_2", dihedral2)
    vsp.SetParmVal(wing_id, "SectTess_U", "XSec_2", 106)   # Number of tessellated curves
    
    # Update the model after changing the second section
    vsp.Update()

    root_mid_airfoil_path = user["root_mid_airfoil_path"]
    tip_airfoil_path = user["tip_airfoil_path"]

    # Update XSec shapes and import airfoils
    xsec_surf = vsp.GetXSecSurf(wing_id, 0)
    vsp.ChangeXSecShape(xsec_surf, 0, vsp.XS_FILE_AIRFOIL)  # Change root section to AF file
    xsec_root = vsp.GetXSec(xsec_surf, 0)
    vsp.ReadFileAirfoil(xsec_root, root_mid_airfoil_path)  # Import airfoil for root and midsections

    vsp.Update()

    xsec_surf = vsp.GetXSecSurf(wing_id, 1)
    vsp.ChangeXSecShape(xsec_surf, 1, vsp.XS_FILE_AIRFOIL)  # Change midsection to AF file
    xsec_mid = vsp.GetXSec(xsec_surf, 1)
    vsp.ReadFileAirfoil(xsec_mid, root_mid_airfoil_path)  # Import airfoil for midsection

    vsp.Update()

    xsec_surf = vsp.GetXSecSurf(wing_id, 2)
    vsp.ChangeXSecShape(xsec_surf, 2, vsp.XS_FILE_AIRFOIL)  # Change tip section to AF file
    xsec_tip = vsp.GetXSec(xsec_surf, 2)
    vsp.ReadFileAirfoil(xsec_tip, tip_airfoil_path)  # Import airfoil for tip section

    surface_area = calculate_wing_area(root_chord1, tip_chord2, span2)

    log_file_path = user["log_file_path"]

    if not baseline_case:
        
        # Generate a descriptive filename based on parameters
        param_str = f"root1_{root_chord1:.3f}_tip2_{tip_chord2:.3f}_span2_{span2:.3f}_sweep2_{sweep2:.3f}_twist2_{twist2:.3f}_dihedral2_{dihedral2:.3f}"
        user["p3d_filename"] = os.path.join(user["p3d_folder"], f"wing_{param_str}.p3d")
        user["stp_filename"] = os.path.join(user["stp_folder"], f"wing_{param_str}.stp")
        user["vsp3_filename"] = os.path.join(user["vsp3_folder"], f"wing_{param_str}.vsp3")

        p3d_filename = user["p3d_filename"]
        stp_filename = user["stp_filename"]
        vsp3_filename = user["vsp3_filename"]

        # Save and export the model
        try:
            vsp.ExportFile(p3d_filename, vsp.SET_ALL, vsp.EXPORT_PLOT3D)

            vsp.WriteVSPFile(vsp3_filename)

            vsp.ExportFile(stp_filename, vsp.SET_ALL, vsp.EXPORT_STEP)
        except Exception as e:
            print(f"Error exporting files: {e}")
            return

        
        print(f"Computing wing model with params: {params}")
        # Run FlightStream and get results
        try:
            cl, cd = run_flightstream(p3d_filename, surface_area)
        except Exception as e:
            print(f"Error running FlightStream: {e}")        

        # Calculate the objective (Cl/Cd)
        if cd != 0:
            cl_cd = cl / cd
        else:
            cl_cd = 0.0

        if cl_cd > best_cl_cd:
            best_cl_cd = cl_cd

        # Log the parameters and the objective value
        with open(log_file_path, "a") as log_file:
            log_file.write(f"Params: {params} -> Area: {surface_area:.3f}  |  Cl: {cl:.4f}  |  Cd: {cd:.4f}  |  Cl/Cd: {cl_cd:.3f}\n")
            print(f"Successfully computed Cl/Cd for these params: {params} -> Area: {surface_area:.3f}  |  Cl: {cl:.4f}  |  Cd: {cd:.4f}  |  Cl/Cd: {cl_cd:.3f}\n")  # Also print to console for real-time monitoring
        
    else:
        
        p3d_filename = user["p3d_baseline"]

        # Save and export the model
        vsp.ExportFile(p3d_filename, vsp.SET_ALL, vsp.EXPORT_PLOT3D)
        print("Optimization started at: " + starting_time + "\n")
        print(f"Computing wing model with params: {params}")

        try:
            cl, cd = run_flightstream(p3d_filename, surface_area)
        except Exception as e:
            print(f"Error running FlightStream: {e}")

        # Calculate the objective (Cl/Cd)
        if cd != 0:
            cl_cd = cl / cd
        else:
            cl_cd = 0.0
        
        baseline_cl_cd = cl_cd
        best_cl_cd = cl_cd

        with open(log_file_path, "a") as log_file:
            log_file.write("Optimization started at: " + starting_time + "\n")
            log_file.write(f"Baseline Params: {params} -> Area: {surface_area:.3f}  |  Cl: {cl:.4f}  |  Cd: {cd:.4f}  |  Cl/Cd: {cl_cd:.3f}\n")
            print(f"Successfully computed Cl/Cd for these baseline params: {params} -> Area: {surface_area:.3f}  |  Cl: {cl:.4f}  |  Cd: {cd:.4f}  |  Cl/Cd: {cl_cd:.3f}\n")  # Also print to console for real-time monitoring
        baseline_case = False

    return cl_cd

class WingOptimization(om.ExplicitComponent):
    """
    Evauluates the lift to drag ratio for a certain configuration
    from running a Flightstream simulation.
    """

    def setup(self):  
        for name in baseline_params.keys():
            self.add_input(name, val=baseline_params[name])
        
        self.add_output('cl_cd', val=0)

    def setup_partials(self):
        for name, bound in bounds.items():
            param_step = (bound[1] - bound[0])/7
            self.declare_partials(of='cl_cd', wrt=name, method='fd', step=param_step)

    def compute(self, inputs, outputs):

        root_chord1 = inputs['root_chord1'][0]
        tip_chord2 = inputs['tip_chord2'][0]
        span2 = inputs['span2'][0]
        sweep2 = inputs['sweep2'][0]
        twist2 = inputs['twist2'][0]
        dihedral2 = inputs['dihedral2'][0]

        params = [root_chord1, tip_chord2, span2, sweep2, twist2, dihedral2]
        if params == list(baseline_params.values()) and baseline_case == False:
            outputs['cl_cd'] = baseline_cl_cd
        else:
            outputs['cl_cd'] = compute_wing_model(params)

if __name__ == "__main__":
    model = om.Group()
    model.add_subsystem('wing_opt', WingOptimization())

    for name, bound in bounds.items():
        print(f"Adding design variable: {name}, bounds: {bound}")
        model.add_design_var("wing_opt." + name, lower=bound[0], upper=bound[1])
    print("Adding objective function: Cl/Cd \n")
    model.add_objective('wing_opt.cl_cd', scaler=-1)

    prob = om.Problem()
    prob.model = model

    prob.driver = om.ScipyOptimizeDriver()
    prob.driver.options['optimizer'] = 'SLSQP'
    prob.driver.options['maxiter'] = 10
    prob.setup()

    for name, initial_val in baseline_params.items():
        prob.model.set_val('wing_opt.' + name, initial_val)

    prob.run_driver()

    log_file_path = user["log_file_path"]
    with open(log_file_path, "a") as log_file:
        for name in baseline_params.keys():
            log_file.write(f"Converging value of {name}: {prob['wing_opt.' + name][0]}" + "\n")
            
            print(f"Converging value of {name}: {prob['wing_opt.' + name][0]}\n")
        
        log_file.write(f"Converging objective function value at: {prob['wing_opt.cl_cd'][0]}" + "\n")
        log_file.write(f"Optimal objective function value at: {best_cl_cd}" + "\n")
        log_file.write("Optimization ended at: " + dt.datetime.now().strftime("%Y-%m-%d %H_%M_%S") + "\n")
        
        print(f"Converging objective function value at: {prob['wing_opt.cl_cd'][0]}" + "\n")
        print(f"Optimal objective function value at: {best_cl_cd}" + "\n")
        print("Optimization ended at: " + dt.datetime.now().strftime("%Y-%m-%d %H_%M_%S") + "\n")
