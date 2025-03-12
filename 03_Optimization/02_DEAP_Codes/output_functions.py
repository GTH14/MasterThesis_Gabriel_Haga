import numpy as np

def get_outputs_from_files(dict_post):
    
# =============================================================================
#     This function uses the dictionary to locate the output files, then load 
#     them and calculate the measure of the objective function
    
#    Inputs:
#    - dict_post : dictionary
#       dictionary containing the information for the post processing part
#    Outputs:
#    -rms_moment: float
#       RMS value for the moment in the Z-direction
# =============================================================================
    
    file_path = dict_post["basename"]
#    Searches for the name of the integral loads file 
    for header_sec in dict_post:
        if ("analysis" in header_sec and 
        dict_post[header_sec]["type"] == "integral_loads" and 
        dict_post[header_sec]["format"] == "dat"):
            file_loads_name = dict_post[header_sec]["name"]
            continue
            
    file_loads_name_and_path = file_path + "_" + file_loads_name
    data = open(file_loads_name_and_path, "r")
    
    data = data.read().splitlines(True)
    sum_thrust = 0
    sum_moment = 0
#    Calculate the rms value for the moment in Z
    for line in data[4:-2]:
        line_float = list(map(tryFloat, line.strip().split()))
        sum_thrust += (line_float[3])**2 
        sum_moment += (line_float[6])**2
    rms_thrust = np.sqrt(1/len(data[4:-2])*sum_thrust)
    rms_moment = np.sqrt(1/len(data[4:-2])*sum_moment)
    
# =============================================================================
#   Still have to define the variable of interest for the aeroacoustic optimi.
# =============================================================================
    for header_sec in dict_post:
        if ("analysis" in header_sec and 
        dict_post[header_sec]["type"] == "aeroacoustic" and 
        dict_post[header_sec]["format"] == "dat"):
            file_acous_name = dict_post[header_sec]["name"]
            name_analysis = header_sec
            continue
        
    file_loads_name_and_path = file_path + "_" + file_acous_name
    
    for timestep in range(1, dict_post[name_analysis]["end_res"]+1):
        data = open(file_loads_name_and_path, "r")
        data = data.read().splitlines(True)
    
    return rms_moment, rms_thrust
            
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []
            
    