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
        "baseline_flighstream_setup": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\Baseline_Fuselage_Setup.fsm",
        "flighstream_resulsts": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\flightstream_results.txt",
        "flighstream_script_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\Flightstream_Script.txt",
        "results_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\flightstream_results.txt",
        "flightstream_exe_path": "C:\\Users\\Hedi Abdellah\\Downloads\\FlightStream_24.1_Windows_x64\\FlightStream_24.1_Windows_x64\\Flightstream.exe",
        "log_file_path": "C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\optimization_log.txt",
        "p3d_folder": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\P3Ds", starting_time),
        "stp_folder": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\STPs", starting_time),
        "vsp3_folder": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\VSP3s", starting_time),
        "p3d_baseline": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\P3Ds", starting_time, "baseline_fuselage.p3d"),
        "stp_baseline": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\STPs", starting_time, "baseline_fuselage.stp"),
        "vsp3_baseline": os.path.join("C:\\Users\\Hedi Abdellah\\Desktop\\Master-Thesis\\Fuselage Optimization OpenMDAO\\VSP3s", starting_time, "baseline_fuselage.vsp3"),
        "p3d_filename": "",
        "stp_filename": "",
        "vsp3_filename": "",
    }
}

# Defining the bounds to loop through.
bounds = {
    'top_0': (40.0, 55.0),
    'bottom_0': (25.0, 45.0),
    'top_1': (4.0, 9.0),
    'bottom_1': (0.0, 4.0),
    'top_2': (-6.0, 0.0),
    'bottom_2': (-6.0, -2.0),
    'top_3': (-22.0, -13.0),
    'right_3': (-30.0, -20.0),
    'bottom_3': (-20.0, -13.0)
}

# Defining the baseline case's parameters.
baseline_params = {
    'top_0': 50,
    'bottom_0': 30,
    'top_1': 6,
    'bottom_1': 2,
    'top_2': -3,
    'bottom_2': -4,
    'top_3': -18,
    'right_3': -29,
    'bottom_3': -15
}      

# Always start with the baseline case first.
baseline_case = True
baseline_cd = None
best_cd = 0

cd_scaler = 100000

# Please change the username accordingly.
username = "Hedi"

user = users[username]

# Create a folder inside P3Ds folder with the starting time as a name
for folder, name in zip(
    [user["p3d_folder"], user["stp_folder"], user["vsp3_folder"]],
    ["P3Ds", "STPs", "VSP3s"]):
    os.makedirs(folder, exist_ok=True)
    print(f"Created a folder for {name}: {folder}")

# Print the baseline file paths for verification
print("Baseline file paths:")
print(f"P3D Baseline: {user['p3d_baseline']}")
print(f"STP Baseline: {user['stp_baseline']}")
print(f"VSP3 Baseline: {user['vsp3_baseline']}")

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
    flightstream_base_script_lines[76] = user["flighstream_resulsts"] + "\n"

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
                    cd = float(data[5]) + float(data[6])  # Summing CDi and CDo for total drag coefficient
                    break
        #print(f"FlightStream results - Cd: {cd}")

    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None

    return cd

def compute_fuselage_model(params):
    global baseline_case
    global baseline_cd
    global best_cd

    # Extract inputs
    top_angle_0, bottom_angle_0, top_angle_1, bottom_angle_1, top_angle_2, bottom_angle_2, top_angle_3, right_angle_3, bottom_angle_3  = params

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

    log_file_path = user["log_file_path"]

    if not baseline_case:
        
        # Generate a descriptive filename based on parameters
        param_str = f"top_0_{top_angle_0:.3f}_bottom_0_{bottom_angle_0:.3f}_top_1_{top_angle_1:.3f}_bottom_1_{bottom_angle_1:.3f}_top_2_{top_angle_2:.3f}_bottom_2_{bottom_angle_2:.3f}_top_3_{top_angle_3:.3f}_right_3_{right_angle_3:.3f}_bottom_3_{bottom_angle_3:.3f}"
        
        user["p3d_filename"] = os.path.join(user["p3d_folder"], f"fuselage_{param_str}.p3d")
        user["stp_filename"] = os.path.join(user["stp_folder"], f"fuselage_{param_str}.stp")
        user["vsp3_filename"] = os.path.join(user["vsp3_folder"], f"fuselage_{param_str}.vsp3")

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


        print(f"Computing fuselage model with params: {params}")

        # Run FlightStream and get results
        cd = run_flightstream(p3d_filename)
        if cd < best_cd:
            best_cd = cd
        # Log the parameters and the objective value
        with open(log_file_path, "a") as log_file:
            log_file.write(f"Params: {params} -> Cd: {cd:.4f}\n")
            print(f"Successfully computed CD for these params: {params} -> Cd: {cd} \n")  # Also print to console for real-time monitoring
            
    else:
        
        p3d_filename = user["p3d_baseline"]
        stp_filename = user["stp_baseline"]
        vsp3_filename = user["vsp3_baseline"]

        # Save and export the model
        try:
            vsp.ExportFile(p3d_filename, vsp.SET_ALL, vsp.EXPORT_PLOT3D)
            vsp.ExportFile(stp_filename, vsp.SET_ALL, vsp.EXPORT_STEP)
            vsp.WriteVSPFile(vsp3_filename)
        except Exception as e:
            print(f"Error exporting files: {e}")
            return

        print("Optimization started at: " + starting_time + "\n")

        print(f"Computing fuselage model with params: {params}")
        try:
            cd = run_flightstream(p3d_filename)
        except Exception as e:
            print(f"Error running FlightStream: {e}")
            # Log the baseline parameters and the calculated Cd
        with open(log_file_path, "a") as log_file:
            log_file.write("Optimization started at: " + starting_time + "\n")
            log_file.write(f"Baseline Params: {params} -> Cd: {cd:.4f}\n")
            print(f"Successfully computed CD for these baseline params: {params} -> Cd: {cd} \n")  # Also print to console for real-time monitoring
        baseline_cd = cd
        best_cd = cd
        baseline_case = False

    return cd*cd_scaler


class FuselageOptimization(om.ExplicitComponent):
    """
    Evauluates the coefficient of drag for a certain configuration
    from running a Flightstream simulation.
    """

    def setup(self):  
        for name in baseline_params.keys():
            self.add_input(name, val=baseline_params[name])
        
        self.add_output('cd', val=0)

    def setup_partials(self):
        for name, bound in bounds.items():
            param_step = (bound[1] - bound[0])/10
            self.declare_partials(of='cd', wrt=name, method= 'fd', step=param_step)

    def compute(self, inputs, outputs): 
        top_0 = inputs['top_0'][0]
        top_1 = inputs['top_1'][0]
        bottom_0 = inputs['bottom_0'][0]
        bottom_1 = inputs['bottom_1'][0]
        top_2 = inputs['top_2'][0]
        bottom_2 = inputs['bottom_2'][0]
        top_3 = inputs['top_3'][0]
        right_3 = inputs['right_3'][0]
        bottom_3 = inputs['bottom_3'][0]

        params = [top_0, bottom_0, top_1, bottom_1, top_2, bottom_2, top_3, right_3, bottom_3]
        if params == list(baseline_params.values()) and baseline_case == False:
            outputs['cd'] = baseline_cd*cd_scaler
        else:
            outputs['cd'] = compute_fuselage_model(params)

if __name__ == "__main__":
    model = om.Group()
    model.add_subsystem('fuselage_opt', FuselageOptimization())

    for name, bound in bounds.items():
        print(f"Adding design variable: {name}, bounds: {bound}")
        model.add_design_var("fuselage_opt." + name, lower=bound[0], upper=bound[1])
    print("Adding objective function: Cd \n")
    model.add_objective('fuselage_opt.cd')

    prob = om.Problem()
    prob.model = model

    prob.driver = om.ScipyOptimizeDriver()
    prob.driver.options['optimizer'] = 'SLSQP'
    prob.driver.options['maxiter'] = 50
    prob.setup()

    for name, initial_val in baseline_params.items():
        prob.model.set_val('fuselage_opt.' + name, initial_val)
    #for name in baseline_params.keys():
    #    prob.set_val("fuselage_opt." + name, baseline_params[name])

    prob.run_driver()

    log_file_path = user["log_file_path"]
    with open(log_file_path, "a") as log_file:
        for name in baseline_params.keys():
            log_file.write(f"Converging value of {name}: {prob['fuselage_opt.' + name][0]}" + "\n")
            
            print(f"Convergin value of {name}: {prob['fuselage_opt.' + name][0]}\n")
        
        log_file.write(f"Converging objective function value at: {prob['fuselage_opt.cd'][0]/cd_scaler}" + "\n")
        log_file.write(f"Optimal objective function value at: {best_cd}" + "\n")
        log_file.write("Optimization ended at: " + dt.datetime.now().strftime("%Y-%m-%d %H_%M_%S") + "\n")
        
        print(f"Converging objective function value at: {prob['fuselage_opt.cd'][0]/cd_scaler}"+ "\n")
        print(f"Optimal objective function value at: {best_cd}" + "\n")
        print("Optimization ended at: " + dt.datetime.now().strftime("%Y-%m-%d %H_%M_%S") + "\n")
