# -*- coding: utf-8 -*-
"""
Created on Fri Aug  2 16:13:42 2024

@author: hedia
"""
import openvsp as vsp
import subprocess
import os
from pyswarm import pso
import shutil

# Define airfoil file paths
root_mid_airfoil_path = r"C:\Users\Hedi Abdellah\Desktop\Masterarbeit\Wing\Airfoils\naca653218-il.dat"
tip_airfoil_path = r"C:\Users\Hedi Abdellah\Desktop\Masterarbeit\Wing\Airfoils\NACA64(1)-212.dat"

#Reads Flightstream Script, gets output STL from compute_wing_model, exports a .txt with data, reads the file and extract Cl and Cd. New feature: calculates surface area and inputs that to the script as well.

def run_flightstream(p3d_file_path, wing_surface_area):
    # Paths to the FlightStream script and results
    flightstream_script_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\Flightstream_Script.txt"
    results_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\flightstream_results.txt"
    flightstream_exe_path = r"C:\Users\Hedi Abdellah\Downloads\FlightStream_24.1_Windows_x64\FlightStream_24.1_Windows_x64\Flightstream.exe"

    # Create a unique path for the modified FlightStream script to avoid overwriting
    modified_script_path = flightstream_script_path.replace("Flightstream_Script.txt", "Flightstream_Script_Modified.txt")
    
    # Copy the template script to a new file
    try:
        shutil.copy(flightstream_script_path, modified_script_path)
        print(f"Successfully created a copy of the script file: {modified_script_path}")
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
    print("Replacing placeholders")
    script_content = script_content.replace("{surface_area}", str(wing_surface_area))
    script_content = script_content.replace("{p3d_file_path}", p3d_file_path)
    
    # Debug: Print script content to verify replacements
    print("Updated script content:\n", script_content)
    
    # Write the updated script to the new script file
    try:
        with open(modified_script_path, "w") as file:
            file.write(script_content)
        print(f"Successfully wrote to the modified script file: {modified_script_path}")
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
                    cl = float(data[4])
                    cd = float(data[5]) + float(data[6])  # Summing CDi and CDo for total drag coefficient
                    break
        print(f"FlightStream results - Cl: {cl}, Cd: {cd}")

    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None

    return cl, cd

#Part of the code that changes parameters. Gets ub and lb from main code and PSO chooses the parameters which are used as input in this section. Then opens VSP and creates the wing and exports STL. 
#Imports STL in run_flightstream function and gets Cl and Cd. Logs results.
def compute_wing_model(params):
    
    # Extract inputs
    root_chord1, tip_chord2, span2, sweep2, twist2, dihedral2 = params

    print(f"Computing wing model with params: {params}")
    
    # Initialize OpenVSP
    vsp.ClearVSPModel()
    
    # Create a new wing
    wing_id = vsp.AddGeom("WING")

    # Symmetry XZ
    SYM_XZ = 2
    vsp.SetParmVal(wing_id, "Sym_Planar_Flag", "sym", SYM_XZ)
    
    # Insert a couple more sections
    vsp.InsertXSec(wing_id, 1, vsp.XS_SIX_SERIES)
    vsp.InsertXSec(wing_id, 2, vsp.XS_SIX_SERIES)
    
    # Cut the original section
    vsp.CutXSec(wing_id, 1)
    
    # Change driver group
    vsp.SetDriverGroup(wing_id, 1, vsp.SPAN_WSECT_DRIVER, vsp.ROOTC_WSECT_DRIVER, vsp.TIPC_WSECT_DRIVER)

    # Tessalation in span direction
    vsp.SetParmVal(vsp.GetParm(wing_id, "Tess_W", "Shape"), 80)
    vsp.SetParmVal(vsp.GetParm(wing_id, "LECluster", "WingGeom"), 0.04)
    vsp.SetParmVal(vsp.GetParm(wing_id, "TECluster", "WingGeom"), 0.09)
    
    # Change parameters for the 1st section
    vsp.SetParmVal(wing_id, "Root_Chord", "XSec_1", root_chord1)
    vsp.SetParmVal(wing_id, "Tip_Chord", "XSec_1", 2.7)
    vsp.SetParmVal(wing_id, "Span", "XSec_1", 2.2)
    vsp.SetParmVal(wing_id, "Sweep", "XSec_1", 0)
    vsp.SetParmVal(wing_id, "Twist", "XSec_1", -0.05)
    vsp.SetParmVal(wing_id, "SectTess_U", "XSec_1", 45)   # Number of tessellated curves
    
    # Update the model after changing the first section
    vsp.Update()
    
    # Change parameters for the 2nd section
    vsp.SetParmVal(wing_id, "Span", "XSec_2", span2)
    vsp.SetParmVal(wing_id, "Tip_Chord", "XSec_2", tip_chord2)
    vsp.SetParmVal(wing_id, "Sweep", "XSec_2", sweep2)
    vsp.SetParmVal(wing_id, "Twist", "XSec_2", twist2)
    vsp.SetParmVal(wing_id, "Dihedral", "XSec_2", dihedral2)
    vsp.SetParmVal(wing_id, "SectTess_U", "XSec_2", 100)   # Number of tessellated curves
    
    # Update the model after changing the second section
    vsp.Update()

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

    vsp.Update()

   # Generate a descriptive filename based on parameters
    param_str = f"root1_{root_chord1:.3f}_tip2_{tip_chord2:.3f}_span2_{span2:.3f}_sweep2_{sweep2:.3f}_twist2_{twist2:.3f}_dihedral2_{dihedral2:.3f}"

    p3d_filename = f"wing_{param_str}.p3d"
    vsp3_filename = f"wing_{param_str}.vsp3"
    stp_filename = f"wing_{param_str}.stp"

    P3D_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\Geometries\P3Ds\\" + p3d_filename
    VSP3_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\Geometries\VSP3s\\" + vsp3_filename
    STP_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\Geometries\STPs\\" + stp_filename
    
   # Export model
    try:
        vsp.ExportFile(P3D_file_path, vsp.SET_ALL, vsp.EXPORT_PLOT3D)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    try:
        vsp.WriteVSPFile(VSP3_file_path)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    try:
        vsp.ExportFile(STP_file_path, vsp.SET_ALL, vsp.EXPORT_STEP)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return

    surface_area = calculate_wing_area(root_chord1, tip_chord2, span2)

    # Run FlightStream and get results
    cl, cd = run_flightstream(P3D_file_path, surface_area)

    # Calculate the objective (Cl/Cd)
    if cd != 0:
        cl_cd = cl / cd
    else:
        cl_cd = 0.0
    
   # Log the parameters and the objective value
    log_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\optimization_log.txt"
    with open(log_file_path, "a") as log_file:
        formatted_params = ", ".join([f"{param:.3f}" for param in params])
        log_file.write(f"Params: [{formatted_params}], Area: {surface_area:.3f} , Cl: {cl:.4f}, Cd: {cd:.4f}, Cl/Cd: {cl_cd:.3f}\n")
        print(f"Params: {params}, Cl/Cd: {cl_cd}")  # Also print to console for real-time monitoring
    
    return -cl_cd  # We return the negative value because we want to maximize Cl/Cd

#Basically compute_wing_model function but with fixed parameters from the bachelor thesis, which will be used as a baseline/ starting point
def initialize_baseline_wing():
# Initial parameters for baseline wing
    baseline_params = [2.719, 0.81, 4.835, 0.0, -2.19, 0.0]
    
    # Initialize OpenVSP
    try:
        vsp.ClearVSPModel()
    except Exception as e:
        print(f"Error initializing OpenVSP model: {e}")
        return
    
    # Create a new wing
    try:
        wing_id = vsp.AddGeom("WING")
    except Exception as e:
        print(f"Error adding new wing geometry: {e}")
        return
    
    # Symmetry XZ
    SYM_XZ = 2
    vsp.SetParmVal(wing_id, "Sym_Planar_Flag", "sym", SYM_XZ)

    # Insert a couple more sections
    try:
        vsp.InsertXSec(wing_id, 1, vsp.XS_SIX_SERIES)
        vsp.InsertXSec(wing_id, 2, vsp.XS_SIX_SERIES)
    except Exception as e:
        print(f"Error inserting sections: {e}")
        return
    
    # Cut the original section
    try:
        vsp.CutXSec(wing_id, 1)
    except Exception as e:
        print(f"Error cutting section: {e}")
        return
    
    # Change driver group
    try:
        vsp.SetDriverGroup(wing_id, 1, vsp.SPAN_WSECT_DRIVER, vsp.ROOTC_WSECT_DRIVER, vsp.TIPC_WSECT_DRIVER)
    except Exception as e:
        print(f"Error setting driver group: {e}")
        return
    
    # Tessalation in span direction
    vsp.SetParmVal(vsp.GetParm(wing_id, "Tess_W", "Shape"), 80)
    vsp.SetParmVal(vsp.GetParm(wing_id, "LECluster", "WingGeom"), 0.04)
    vsp.SetParmVal(vsp.GetParm(wing_id, "TECluster", "WingGeom"), 0.09)

    # Set parameters for the 1st section
    try:
        vsp.SetParmVal(wing_id, "Root_Chord", "XSec_1", baseline_params[0])
        vsp.SetParmVal(wing_id, "Tip_Chord", "XSec_1", 2.7)
        vsp.SetParmVal(wing_id, "Span", "XSec_1", 2.2)
        vsp.SetParmVal(wing_id, "Sweep", "XSec_1", 0)
        vsp.SetParmVal(wing_id, "Twist", "XSec_1", -0.05)
        vsp.SetParmVal(wing_id, "SectTess_U", "XSec_1", 45)   # Number of tessellated curves
    except Exception as e:
        print(f"Error setting parameters for section 1: {e}")
        return
    
    # Update the model after changing the first section
    try:
        vsp.Update()
    except Exception as e:
        print(f"Error updating model after section 1: {e}")
        return
    
    # Set parameters for the 2nd section
    try:
        vsp.SetParmVal(wing_id, "Span", "XSec_2", baseline_params[2])
        vsp.SetParmVal(wing_id, "Tip_Chord", "XSec_2", baseline_params[1])
        vsp.SetParmVal(wing_id, "Sweep", "XSec_2", baseline_params[3])
        vsp.SetParmVal(wing_id, "Twist", "XSec_2", baseline_params[4])
        vsp.SetParmVal(wing_id, "Dihedral", "XSec_2", baseline_params[5])
        vsp.SetParmVal(wing_id, "SectTess_U", "XSec_2", 100)   # Number of tessellated curves
    except Exception as e:
        print(f"Error setting parameters for section 2: {e}")
        return
    
    # Update the model after changing the second section
    try:
        vsp.Update()
    except Exception as e:
        print(f"Error updating model after section 2: {e}")
        return
    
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

    # Define the paths for export
    P3D_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\Geometries\P3Ds\baseline_wing.p3d"
    VSP3_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\Geometries\VSP3s\Wing_Baseline.vsp3"
    STP_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\Geometries\STPs\Wing_Baseline.stp"
    
    # Export the baseline model
    try:
        vsp.ExportFile(P3D_file_path, vsp.SET_ALL, vsp.EXPORT_PLOT3D)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    try:
       vsp.WriteVSPFile(VSP3_file_path)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    try:
        vsp.ExportFile(STP_file_path, vsp.SET_ALL, vsp.EXPORT_STEP)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    # Calculate the baseline wing area
    surface_area = calculate_wing_area(baseline_params[0], baseline_params[1], baseline_params[2])
    print(f"Calculated Surface Area: {surface_area}")

    # Run FlightStream and get baseline results
    try:
        cl, cd = run_flightstream(P3D_file_path, surface_area)
        # Calculate the baseline Cl/Cd
        if cd != 0:
            baseline_cl_cd = cl / cd
        else:
            baseline_cl_cd = 0.0

        print(f"Baseline Cl/Cd: {baseline_cl_cd}")
    except Exception as e:
        print(f"Error running FlightStream: {e}")

        # Log the baseline parameters and the calculated Cl/Cd
    log_file_path = r"C:\Users\Hedi Abdellah\Desktop\Master-Thesis\Wing Optimization PSO\optimization_log.txt"
    with open(log_file_path, "a") as log_file:
        log_file.write(f"Baseline Params: {baseline_params}, Area: {surface_area:.3f} , Cl: {cl:.3f}, Cd: {cd:.3f}, Cl/Cd: {baseline_cl_cd}\n")
        print(f"Baseline Params: {baseline_params}, Cl/Cd: {baseline_cl_cd}")  # Also print to console for real-time monitoring


#Calculates the surface area of the wing 
def calculate_wing_area(root_chord1, tip_chord2, span2):
    # Simple trapezoidal area calculation for a tapered wing
    #surface_area = (root_chord1 + tip_chord2) * (span2 + 2.2)
    surface_area = 2.2*(2.7 + root_chord1) + span2 * (2.7 + tip_chord2)
    return surface_area 

# Initialize the baseline wing
initialize_baseline_wing()

# Define bounds for the design variables
#root1 tip2 span2 sweep2 twist2 dihedral2 
lb = [2.5, 0.75, 3.5, 0.0, -2.5, -1.1]  # Lower bounds
ub = [2.72, 0.91, 5.5, 10.0, -1.5, 0.0]  # Upper bounds

# Run PSO
best_params, best_value = pso(compute_wing_model, lb, ub, swarmsize=6, maxiter=50)

# Print the optimized parameters
print("Optimized parameters:")
param_names = ['root_chord1', 'twist1', 'tip_chord2', 'span2', 'sweep2', 'twist2', 'dihedral2']
for name, value in zip(param_names, best_params):
    print(f"{name}: {value}")

# Print the optimized Cl/Cd
print(f"Optimized Cl/Cd: {-best_value}")  # Negate back to get the actual Cl/Cd value


#still to do:
#Control U and W mesh settings -> find the optimum