# -*- coding: utf-8 -*-
"""
Created on Fri Aug  2 16:13:42 2024

@author: hedia
"""
import openvsp as vsp # type: ignore
import subprocess
import os
from pyswarm import pso
import shutil

# Define the paths of the users of the code. The code will be used by two users, Hedi and Denis. The paths are different for each user.
users = {
    "Hedi": {
        "baseline_flighstream_setup": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\Baseline_Fuselage_Setup.fsm",
        "flighstream_results": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\flightstream_results.txt",
        "flighstream_script_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\Flightstream_Script.txt",
        "results_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\flightstream_results.txt",
        "flightstream_exe_path": "C:\\Users\\Hedi Abdellah\\Downloads\\FlightStream_24.1_Windows_x64\\FlightStream_24.1_Windows_x64\\Flightstream.exe",
        "log_file_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\optimization_log.txt",
        "p3d_baseline": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\geometries\\P3Ds\\baseline_fuselage.p3d",
        "p3d_filename": "",
    }
}

# Please change the username accordingly.
username = "Hedi"

user = users[username]

#Reads Flightstream Script, gets output STL from compute_fuselage_model, exports a .txt with data, reads the file and extract the Cd.

def run_flightstream(p3d_file_path):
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
    
    flightstream_base_script_lines[6] = user["baseline_flighstream_setup"] + "\n"
    flightstream_base_script_lines[76] = user["flighstream_results"] + "\n"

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
                    cd = float(data[5]) + float(data[6])  # Summing CDi and CDo for total drag coefficient
                    break
        print(f"FlightStream results - Cd: {cd}")

    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None

    return cd

#Part of the code that changes parameters. Gets ub and lb from main code and PSO chooses the parameters which are used as input in this section. Then opens VSP and creates the wing and exports STL. 
#Imports STL in run_flightstream function and gets Cd. Logs results.
def compute_fuselage_model(params):
    
    # Extract inputs
    top_angle_0, bottom_angle_0, top_angle_1, bottom_angle_1, top_angle_2, bottom_angle_2, top_angle_3, right_angle_3, bottom_angle_3  = params

    print(f"Computing fuselage model with params: {params}")
    
    # Initialize OpenVSP
    vsp.ClearVSPModel()
    
    # Create a new fuselage
    fuselage_id = vsp.AddGeom("FUSELAGE")

    #Removing the middle cross section.
    vsp.CutXSec(fuselage_id, 2)

    #Getting the surface of the fuselage.
    xsec_surf = vsp.GetXSecSurf(fuselage_id, 0)

    #Change W Tesselation
    w_tess_param = vsp.FindParm(fuselage_id, "Tess_W", "Shape")
    vsp.SetParmVal(w_tess_param, 60)

    #Changing the cross section shapes of the fuselage.
    vsp.ChangeXSecShape(xsec_surf, 1, vsp.XS_GENERAL_FUSE)
    vsp.ChangeXSecShape(xsec_surf, 2, vsp.XS_GENERAL_FUSE)
    vsp.ChangeXSecShape(xsec_surf, 3, vsp.XS_ELLIPSE)

    #Trailing and leading points.
    xsec_3 = vsp.GetXSec(xsec_surf, 3)
    xsec_0 = vsp.GetXSec(xsec_surf, 0)

    #Trailing and leading sections.
    xsec_2 = vsp.GetXSec(xsec_surf, 2)
    xsec_1 = vsp.GetXSec(xsec_surf, 1)

    vsp.SetXSecWidth(xsec_3, 0.2)
    vsp.SetXSecHeight(xsec_3, 0.2)

    #Setting the height and width of section 1 and 2
    vsp.SetXSecWidth(xsec_2, 2.27)
    vsp.SetXSecHeight(xsec_2, 2)

    vsp.SetXSecWidth(xsec_1, 2.3)
    vsp.SetXSecHeight(xsec_1, 2.1)

    #Setting the length of the fuselage.
    fuselage_length_parm = vsp.FindParm(fuselage_id, "Length", "Design")
    vsp.SetParmVal(fuselage_length_parm, 11)

    #Finding the location parameters of the cross sections and points.
    xsec_3_zloc = vsp.GetXSecParm(xsec_3, "ZLocPercent")
    vsp.SetParmVal(xsec_3_zloc, 0.01914)

    xsec_2_xloc = vsp.GetXSecParm(xsec_2, "XLocPercent")
    xsec_2_zloc = vsp.GetXSecParm(xsec_2, "ZLocPercent")
    vsp.SetParmVal(xsec_2_xloc, 1-0.46)
    vsp.SetParmVal(xsec_2_zloc, 0.01627)

    xsec_1_xloc = vsp.GetXSecParm(xsec_1, "XLocPercent")
    xsec_1_zloc = vsp.GetXSecParm(xsec_1, "ZLocPercent")
    vsp.SetParmVal(xsec_1_xloc, 1-0.8)
    vsp.SetParmVal(xsec_1_zloc, 0.012)

    xsec_0_zloc = vsp.GetXSecParm(xsec_0, "ZLocPercent")
    xsec_0_yrot = vsp.GetXSecParm(xsec_0, "YRotate")
    vsp.SetParmVal(xsec_0_zloc, -0.00620)
    vsp.SetParmVal(xsec_0_yrot, -10)

    #Finding the symmetry parameters for the top and bottom of the trailing and leading sections.
    xsec_0_TB_symmetry = vsp.GetXSecParm(xsec_0, "TBSym")
    xsec_1_TB_symmetry = vsp.GetXSecParm(xsec_1, "TBSym")
    xsec_2_TB_symmetry = vsp.GetXSecParm(xsec_2, "TBSym")
    xsec_3_TB_symmetry = vsp.GetXSecParm(xsec_3, "TBSym")

    #Breaking the symmetry of the top and bottom of the trailing and leading sections.
    vsp.SetParmVal(xsec_0_TB_symmetry, False)
    vsp.SetParmVal(xsec_1_TB_symmetry, False)
    vsp.SetParmVal(xsec_2_TB_symmetry, False)
    vsp.SetParmVal(xsec_3_TB_symmetry, False)

    #Setting up section 2
    xsec_2_bottanangle = vsp.GetXSecParm(xsec_2, "BotTanAngle")
    xsec_2_topstr = vsp.GetXSecParm(xsec_2, "TopStr")
    xsec_2_botstr = vsp.GetXSecParm(xsec_2, "BotStr")
    xsec_2_upstr = vsp.GetXSecParm(xsec_2, "UpStr")
    xsec_2_lowstr = vsp.GetXSecParm(xsec_2, "LowStr")
    xsec_2_TessU = vsp.GetXSecParm(xsec_2, "SectTess_U")

    vsp.SetParmVal(xsec_2_bottanangle, 93.5)
    vsp.SetParmVal(xsec_2_topstr, 1.03800)
    vsp.SetParmVal(xsec_2_botstr, 1.33000)
    vsp.SetParmVal(xsec_2_upstr, 0.87600)
    vsp.SetParmVal(xsec_2_lowstr, 1)
    vsp.SetParmVal(xsec_2_TessU, 65)

    #Setting up section 1
    xsec_1_toptanangle = vsp.GetXSecParm(xsec_1, "TopTanAngle")
    xsec_1_topstr = vsp.GetXSecParm(xsec_1, "TopStr")
    xsec_1_botstr = vsp.GetXSecParm(xsec_1, "BotStr")
    xsec_1_upstr = vsp.GetXSecParm(xsec_1, "UpStr")
    xsec_1_lowstr = vsp.GetXSecParm(xsec_1, "LowStr")
    xsec_1_TessU = vsp.GetXSecParm(xsec_1, "SectTess_U")

    vsp.SetParmVal(xsec_1_toptanangle, 84)
    vsp.SetParmVal(xsec_1_topstr, 0.8)
    vsp.SetParmVal(xsec_1_botstr, 1.6)
    vsp.SetParmVal(xsec_1_upstr, 1.18)
    vsp.SetParmVal(xsec_1_lowstr, 0.475)
    vsp.SetParmVal(xsec_1_TessU, 65)

    #Setting up section 0
    xsec_3_TessU = vsp.GetXSecParm(xsec_3, "SectTess_U")
    vsp.SetParmVal(xsec_3_TessU, 65)

    ###############################################################
    #################### Parameters Section #######################
    ###############################################################

    #SECTION 0
    xsec_0_top_angle = vsp.GetXSecParm(xsec_0, "TopLAngle")
    xsec_0_bottom_angle = vsp.GetXSecParm(xsec_0, "BottomLAngle")
    xsec_0_right_angle = vsp.GetXSecParm(xsec_0, "RightLAngle")

    vsp.SetParmVal(xsec_0_top_angle, top_angle_0)       #to change
    vsp.SetParmVal(xsec_0_right_angle, 45)     #Fix
    vsp.SetParmVal(xsec_0_bottom_angle, bottom_angle_0)    #to change

    #SECTION 1 
    xsec_1_bottom_angle = vsp.GetXSecParm(xsec_1, "BottomLAngle")
    xsec_1_top_angle = vsp.GetXSecParm(xsec_1, "TopLAngle")
    xsec_1_right_angle = vsp.GetXSecParm(xsec_1, "RightLAngle")

    vsp.SetParmVal(xsec_1_top_angle, top_angle_1)    #to change
    vsp.SetParmVal(xsec_1_right_angle, 4)  #FIX
    vsp.SetParmVal(xsec_1_bottom_angle, bottom_angle_1) #to change

    #SECTION 2 
    xsec_2_bottom_angle = vsp.GetXSecParm(xsec_2, "BottomLAngle")
    xsec_2_top_angle = vsp.GetXSecParm(xsec_2, "TopLAngle")
    xsec_2_right_angle = vsp.GetXSecParm(xsec_2, "RightLAngle")

    vsp.SetParmVal(xsec_2_top_angle, top_angle_2)    #to change
    vsp.SetParmVal(xsec_2_right_angle, -3)  #FIX
    vsp.SetParmVal(xsec_2_bottom_angle, bottom_angle_2) #to change

    #SECTION 3 (Tail)
    xsec_3_top_angle = vsp.GetXSecParm(xsec_3, "TopLAngle")
    xsec_3_bottom_angle = vsp.GetXSecParm(xsec_3, "BottomLAngle")
    xsec_3_right_angle = vsp.GetXSecParm(xsec_3, "RightLAngle")

    vsp.SetParmVal(xsec_3_top_angle, top_angle_3)    #to change 
    vsp.SetParmVal(xsec_3_right_angle, right_angle_3)  #to change
    vsp.SetParmVal(xsec_3_bottom_angle, bottom_angle_3) #to change

    #Update the fuselage geometry.
    vsp.Update()

    # Generate a descriptive filename based on parameters
    param_str = f"top_0_{top_angle_0:.3f}_bottom_0_{bottom_angle_0:.3f}_top_1_{top_angle_1:.3f}_bottom_1_{bottom_angle_1:.3f}_top_2_{top_angle_2:.3f}_bottom_2_{bottom_angle_2:.3f}_top_3_{top_angle_3:.3f}_right_3_{right_angle_3:.3f}_bottom_3_{bottom_angle_3:.3f}"
    
    p3d_filename_hedi = f"C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\geometries\\P3Ds\\fuselage_{param_str}.p3d"
    vsp3_filename_hedi = f"C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\geometries\\VSP3s\\fuselage_{param_str}.vsp3"
    stp_filename_hedi = f"C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization PSO\\geometries\\STPs\\fuselage_{param_str}.stp"

    p3d_filename_denis = f"C:\\Users\\denni\\Documents\\GitHub\\Master-Thesis\\Fuselage Optimization PSO\\P3Ds\\fuselage_{param_str}.p3d"

    if username == "Hedi":
        user["p3d_filename"] = p3d_filename_hedi
        user["vsp3_filename"] = vsp3_filename_hedi
        user["stp_filename"] = stp_filename_hedi
    elif username == "Denis":
        user["p3d_filename"] = p3d_filename_denis

    p3d_filename = user["p3d_filename"]
    
    # Save and export the model

    try:
        vsp.ExportFile(p3d_filename, vsp.SET_ALL, vsp.EXPORT_PLOT3D)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    try:
        vsp.WriteVSPFile(vsp3_filename_hedi)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    try:
        vsp.ExportFile(stp_filename_hedi, vsp.SET_ALL, vsp.EXPORT_STEP)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return

    # Run FlightStream and get results
    cd = run_flightstream(p3d_filename)
    
    # Log the parameters and the objective value
    log_file_path = user["log_file_path"]
    with open(log_file_path, "a") as log_file:
        formatted_params = ", ".join([f"{param:.3f}" for param in params])
        log_file.write(f"Params: [{formatted_params}] , Cd: {cd:.4f}\n")
        print(f"Params: {params}, Cd: {cd}")  # Also print to console for real-time monitoring
    
    return cd  # We return the negative value because we want to maximize Cd

#Basically compute_wing_model function but with fixed parameters from the bachelor thesis, which will be used as a baseline/ starting point
def initialize_baseline_fuselage():
# Initial parameters for baseline wing
    baseline_params = [50, 30, 6, 2, -3, -4, -18, -29, -15]
    
    # Initialize OpenVSP
    vsp.ClearVSPModel()
    
    # Create a new fuselage
    fuselage_id = vsp.AddGeom("FUSELAGE")

    #Removing the middle cross section.
    vsp.CutXSec(fuselage_id, 2)

    #Getting the surface of the fuselage.
    xsec_surf = vsp.GetXSecSurf(fuselage_id, 0)

    #Change W Tesselation
    w_tess_param = vsp.FindParm(fuselage_id, "Tess_W", "Shape")
    vsp.SetParmVal(w_tess_param, 60)

    #Changing the cross section shapes of the fuselage.
    vsp.ChangeXSecShape(xsec_surf, 1, vsp.XS_GENERAL_FUSE)
    vsp.ChangeXSecShape(xsec_surf, 2, vsp.XS_GENERAL_FUSE)
    vsp.ChangeXSecShape(xsec_surf, 3, vsp.XS_ELLIPSE)

    #Trailing and leading points.
    xsec_3 = vsp.GetXSec(xsec_surf, 3)
    xsec_0 = vsp.GetXSec(xsec_surf, 0)

    #Trailing and leading sections.
    xsec_2 = vsp.GetXSec(xsec_surf, 2)
    xsec_1 = vsp.GetXSec(xsec_surf, 1)

    vsp.SetXSecWidth(xsec_3, 0.2)
    vsp.SetXSecHeight(xsec_3, 0.2)

    #Setting the height and width of section 1 and 2
    vsp.SetXSecWidth(xsec_2, 2.27)
    vsp.SetXSecHeight(xsec_2, 2)

    vsp.SetXSecWidth(xsec_1, 2.3)
    vsp.SetXSecHeight(xsec_1, 2.1)

    #Setting the length of the fuselage.
    fuselage_length_parm = vsp.FindParm(fuselage_id, "Length", "Design")
    vsp.SetParmVal(fuselage_length_parm, 11)

    #Finding the location parameters of the cross sections and points.
    xsec_3_zloc = vsp.GetXSecParm(xsec_3, "ZLocPercent")
    vsp.SetParmVal(xsec_3_zloc, 0.01914)

    xsec_2_xloc = vsp.GetXSecParm(xsec_2, "XLocPercent")
    xsec_2_zloc = vsp.GetXSecParm(xsec_2, "ZLocPercent")
    vsp.SetParmVal(xsec_2_xloc, 1-0.46)
    vsp.SetParmVal(xsec_2_zloc, 0.01627)

    xsec_1_xloc = vsp.GetXSecParm(xsec_1, "XLocPercent")
    xsec_1_zloc = vsp.GetXSecParm(xsec_1, "ZLocPercent")
    vsp.SetParmVal(xsec_1_xloc, 1-0.8)
    vsp.SetParmVal(xsec_1_zloc, 0.012)

    xsec_0_zloc = vsp.GetXSecParm(xsec_0, "ZLocPercent")
    xsec_0_yrot = vsp.GetXSecParm(xsec_0, "YRotate")
    vsp.SetParmVal(xsec_0_zloc, -0.00620)
    vsp.SetParmVal(xsec_0_yrot, -10)

    #Finding the symmetry parameters for the top and bottom of the trailing and leading sections.
    xsec_0_TB_symmetry = vsp.GetXSecParm(xsec_0, "TBSym")
    xsec_1_TB_symmetry = vsp.GetXSecParm(xsec_1, "TBSym")
    xsec_2_TB_symmetry = vsp.GetXSecParm(xsec_2, "TBSym")
    xsec_3_TB_symmetry = vsp.GetXSecParm(xsec_3, "TBSym")

    #Breaking the symmetry of the top and bottom of the trailing and leading sections.
    vsp.SetParmVal(xsec_0_TB_symmetry, False)
    vsp.SetParmVal(xsec_1_TB_symmetry, False)
    vsp.SetParmVal(xsec_2_TB_symmetry, False)
    vsp.SetParmVal(xsec_3_TB_symmetry, False)

    #Setting up section 2
    xsec_2_bottanangle = vsp.GetXSecParm(xsec_2, "BotTanAngle")
    xsec_2_topstr = vsp.GetXSecParm(xsec_2, "TopStr")
    xsec_2_botstr = vsp.GetXSecParm(xsec_2, "BotStr")
    xsec_2_upstr = vsp.GetXSecParm(xsec_2, "UpStr")
    xsec_2_lowstr = vsp.GetXSecParm(xsec_2, "LowStr")
    xsec_2_TessU = vsp.GetXSecParm(xsec_2, "SectTess_U")

    vsp.SetParmVal(xsec_2_bottanangle, 93.5)
    vsp.SetParmVal(xsec_2_topstr, 1.03800)
    vsp.SetParmVal(xsec_2_botstr, 1.33000)
    vsp.SetParmVal(xsec_2_upstr, 0.87600)
    vsp.SetParmVal(xsec_2_lowstr, 1)
    vsp.SetParmVal(xsec_2_TessU, 65)

    #Setting up section 1
    xsec_1_toptanangle = vsp.GetXSecParm(xsec_1, "TopTanAngle")
    xsec_1_topstr = vsp.GetXSecParm(xsec_1, "TopStr")
    xsec_1_botstr = vsp.GetXSecParm(xsec_1, "BotStr")
    xsec_1_upstr = vsp.GetXSecParm(xsec_1, "UpStr")
    xsec_1_lowstr = vsp.GetXSecParm(xsec_1, "LowStr")
    xsec_1_TessU = vsp.GetXSecParm(xsec_1, "SectTess_U")

    vsp.SetParmVal(xsec_1_toptanangle, 84)
    vsp.SetParmVal(xsec_1_topstr, 0.8)
    vsp.SetParmVal(xsec_1_botstr, 1.6)
    vsp.SetParmVal(xsec_1_upstr, 1.18)
    vsp.SetParmVal(xsec_1_lowstr, 0.475)
    vsp.SetParmVal(xsec_1_TessU, 65)

    #Setting up section 3
    xsec_3_TessU = vsp.GetXSecParm(xsec_3, "SectTess_U")
    vsp.SetParmVal(xsec_3_TessU, 65)

    ###############################################################
    #################### Parameters Section #######################
    ###############################################################

    #SECTION 0
    xsec_0_top_angle = vsp.GetXSecParm(xsec_0, "TopLAngle")
    xsec_0_bottom_angle = vsp.GetXSecParm(xsec_0, "BottomLAngle")
    xsec_0_right_angle = vsp.GetXSecParm(xsec_0, "RightLAngle")

    vsp.SetParmVal(xsec_0_top_angle, baseline_params[0])       #to change
    vsp.SetParmVal(xsec_0_right_angle, 45)     #Fix
    vsp.SetParmVal(xsec_0_bottom_angle, baseline_params[1])    #to change

    #SECTION 1 
    xsec_1_bottom_angle = vsp.GetXSecParm(xsec_1, "BottomLAngle")
    xsec_1_top_angle = vsp.GetXSecParm(xsec_1, "TopLAngle")
    xsec_1_right_angle = vsp.GetXSecParm(xsec_1, "RightLAngle")

    vsp.SetParmVal(xsec_1_top_angle, baseline_params[2])    #to change
    vsp.SetParmVal(xsec_1_right_angle, 4)  #FIX
    vsp.SetParmVal(xsec_1_bottom_angle, baseline_params[3]) #to change

    #SECTION 2 
    xsec_2_bottom_angle = vsp.GetXSecParm(xsec_2, "BottomLAngle")
    xsec_2_top_angle = vsp.GetXSecParm(xsec_2, "TopLAngle")
    xsec_2_right_angle = vsp.GetXSecParm(xsec_2, "RightLAngle")

    vsp.SetParmVal(xsec_2_top_angle, baseline_params[4])    #to change
    vsp.SetParmVal(xsec_2_right_angle, -3)  #FIX
    vsp.SetParmVal(xsec_2_bottom_angle, baseline_params[5]) #to change

    #SECTION 3 (Tail)
    xsec_3_top_angle = vsp.GetXSecParm(xsec_3, "TopLAngle")
    xsec_3_bottom_angle = vsp.GetXSecParm(xsec_3, "BottomLAngle")
    xsec_3_right_angle = vsp.GetXSecParm(xsec_3, "RightLAngle")

    vsp.SetParmVal(xsec_3_top_angle, baseline_params[6])    #to change 
    vsp.SetParmVal(xsec_3_right_angle, baseline_params[7])  #to change
    vsp.SetParmVal(xsec_3_bottom_angle, baseline_params[8]) #to change

    #Update the fuselage geometry.
    vsp.Update() 

    # Define the paths for export
    P3D_file_path = user["p3d_baseline"]
    
    # Export the baseline model
    try:
        vsp.ExportFile(P3D_file_path, vsp.SET_ALL, vsp.EXPORT_PLOT3D)
    except Exception as e:
        print(f"Error exporting files: {e}")
        return
    
    # Run FlightStream and get baseline results
    try:
        cd = run_flightstream(P3D_file_path)
        
        print(f"Baseline Cd: {cd}")
    except Exception as e:
        print(f"Error running FlightStream: {e}")

        # Log the baseline parameters and the calculated Cl/Cd
    log_file_path = user["log_file_path"]
    with open(log_file_path, "a") as log_file:
        log_file.write(f"Baseline Params: {baseline_params}, Cd: {cd:.3f}\n")
        print(f"Baseline Params: {baseline_params}, Cd: {cd}")  # Also print to console for real-time monitoring



# Initialize the baseline fuselage
initialize_baseline_fuselage()

# Define bounds for the design variables
#top0 bottom0 top1 bottom1 top2 bottom2 top3 right3 bottom3 
lb = [40, 25, 4.0, 0.0, -6, -6, -22, -30, -20]  # Lower bounds
ub = [55, 45, 9.0, 4.0, 0, -2, -13, -20, -13]  # Upper bounds

# Run PSO
best_params, best_value = pso(compute_fuselage_model, lb, ub, swarmsize=10, maxiter=50)

# Print the optimized parameters
print("Optimized parameters:")
param_names = ['top_0', 'bottom_0', 'top_1', 'bottom_1', 'top_2', 'bottom_2', 'top_3', 'right_3', 'bottom_3']
for name, value in zip(param_names, best_params):
    print(f"{name}: {value}")

# Print the optimized Cd
print(f"Optimized Cd: {best_value}")  # Negate back to get the actual Cd value


#still to do:
#Control U and W mesh settings -> find the optimum