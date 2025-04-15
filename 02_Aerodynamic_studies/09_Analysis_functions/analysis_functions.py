import numpy as np
import matplotlib.pyplot as plt
import csv
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return
    
def load_extract(file_path, start_index = 5, end_index = 5):
# =============================================================================
#     Extract loads from DUST integral loads output file
#       Inputs:
#       - file_path: str
#           Path of the output file in string format
#       - start_index: int
#           Index where it begins to extract (avoid initial errors)
#       - end_index: int
#           Value of which would be remove from the extraction (avoid instabilities at the final steps)
# =============================================================================

    data = open(file_path, 'r')
    data = data.read().splitlines(True)
    loads = np.zeros((len(data[start_index:-end_index]), 6))
    time = np.zeros((len(data[start_index:-end_index]), 1))
    for index, line in enumerate(data[start_index:-end_index]):
        line_float = list(map(tryFloat, line.strip().split()))
        time[index] = line_float[0]
        loads[index, :] = line_float[1:7]
    return loads, time

def read_pressure_dist_csv(file_name):
    with open(file_name, newline='') as csvfile:
        file = csv.reader(csvfile,delimiter=',')
        pressure = []
        chords = []
        for line in file:
            pressure.append(tryFloat(line[1][:12]))
            chords.append(tryFloat(line[0]))
    return pressure, chords



def read_pressure_data_csv(file_name):
    with open(file_name, newline='') as csvfile:
        file = csv.reader(csvfile,delimiter=',')
        pressure = []
        chords = []
        for line in file:
            pressure.append(tryFloat(line[1]))
            chords.append(tryFloat(line[0]))
    return pressure, chords

def read_loads_data_csv(file_name):
    with open(file_name, newline='') as csvfile:
        file = csv.reader(csvfile,delimiter=',')
        loads = []
        azimuth = []
        for line in file:
            loads.append(tryFloat(line[1]))
            azimuth.append(tryFloat(line[0]))
    return np.array(loads), azimuth

#def read_integral_load_outputs(file_name):
##    file_name = dict_post["Data name information"]["basename"]+"_"+dict_post["analysis_loads"]["name"]+".dat"
#    data = open(file_name, 'r')
#    
#    data = data.read().splitlines(True)
#
#    start_index = user_defined["remove_data_start_index"]
#    end_index = 
#    
#    rot_rate = user_defined["rot_rate"]
#    
#    loads = np.zeros((len(data[start_index:-end_index]), 6))
#    thrust = np.zeros((len(data[start_index:-end_index]),1))
#    thrust_transformed = np.zeros((len(data[start_index:-end_index]),1))
#    torque = np.zeros((len(data[start_index:-end_index]),1))
#    
#    inclination = user_defined["inclination"]*np.pi/180
#    for index, line in enumerate(data[start_index:-end_index]):
#        line_float = list(map(tryFloat, line.strip().split()))
#        loads[index, :] = line_float[1:7]
#        thrust[index] = loads[index, 2]
#        thrust_transformed = loads[index, 0]*np.sin(inclination) + loads[index, 2]*np.cos(inclination)
#        torque[index] = loads[index, 5]
#    
#    pass
if __name__ == "__main__":
    file1 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base.dat"
    file2 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base_ref_rotor_01.dat"
    file3 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base_ref_propeller.dat"
    file4 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base_ref_rotor.dat"
#    file5 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base_ref_inertial.dat"
    
    loads1, time1 = load_extract(file1, start_index=216)
    loads2, time2 = load_extract(file2, start_index=216)
    loads3, time3 = load_extract(file3, start_index=216)
    loads4, time4 = load_extract(file4, start_index=216)
#    loads5, time5 = load_extract(file5, start_index=200)
    
    plt.figure(1)
    plt.plot(time1, loads1[:, 0], linestyle="--", label = "ref_MovBody00")
    plt.plot(time2, loads2[:, 0], linestyle=":", label = "ref_rotor_01")
    plt.plot(time3, loads3[:, 0], linestyle=":", label = "propeller")
    plt.plot(time4, loads4[:, 0], label = "ref_rotor")
#    plt.plot(time4, loads5[:, 0], label = "inertial")
    plt.legend()
    plt.figure(2)
    plt.plot(time1, loads1[:, 1], linestyle="--", label = "ref_MovBody00")
    plt.plot(time2, loads2[:, 1], linestyle=":", label = "ref_rotor_01")
    plt.plot(time3, loads3[:, 1], linestyle=":", label = "ref_propeller")
    plt.plot(time4, loads4[:, 1], label = "ref_rotor")
#    plt.plot(time4, loads5[:, 1], label = "inertial")
    plt.legend()
    plt.figure(3)
    plt.plot(time1, loads1[:, 2], linestyle="--", label = "ref_MovBody00")
    plt.plot(time2, loads2[:, 2], linestyle=":", label = "ref_rotor_01")
    plt.plot(time3, loads3[:, 2], linestyle=":", label = "ref_propeller")
    plt.plot(time4, loads4[:, 2], label = "ref_rotor")
#    plt.plot(time4, loads5[:, 2], label = "inertial")
    plt.legend()
    plt.figure(4)
    plt.plot(time1, loads1[:, 3], linestyle="--", label = "ref_MovBody00")
    plt.plot(time2, loads2[:, 3], linestyle=":", label = "ref_rotor_01")
    plt.plot(time3, loads3[:, 3], linestyle=":", label = "ref_propeller")
    plt.plot(time4, loads4[:, 3], label = "ref_rotor")
#    plt.plot(time4, loads5[:, 3], label = "inertial")
    plt.legend()
    plt.figure(5)
    plt.plot(time1, loads1[:, 4], linestyle="--", label = "ref_MovBody00")
    plt.plot(time2, loads2[:, 4], linestyle=":", label = "ref_rotor_01")
    plt.plot(time3, loads3[:, 4], linestyle=":", label = "ref_propeller")
    plt.plot(time4, loads4[:, 4], label = "ref_rotor")
#    plt.plot(time4, loads5[:, 4], label = "inertial")
    plt.legend()
    plt.figure(6)
    plt.plot(time1, loads1[:, 5], linestyle="--", label = "ref_MovBody00")
    plt.plot(time2, loads2[:, 5], linestyle=":", label = "ref_rotor_01")
    plt.plot(time3, loads3[:, 5], linestyle=":", label = "ref_propeller")
    plt.plot(time4, loads4[:, 5], label = "ref_rotor")
#    plt.plot(time4, loads5[:, 5], label = "inertial")
    plt.legend()
    
#    plt.figure(7)
#    fx_rotor1 =  loads2[:, 0]*np.transpose(np.cos(62*(time2-time2[0])))[0]-loads2[:, 1]*np.transpose(np.sin(62*(time2-time2[0])))[0]
#    fy_rotor1 =  loads1[:, 0]*np.transpose(np.sin(62*(time2-time2[0])))[0]+loads1[:, 1]*np.transpose(np.cos(62*(time2-time2[0])))[0]
#    fx_real_rotor1 = fx_rotor1*np.cos(5*np.pi/180)-loads2[:, 2]*np.sin(5*np.pi/180)
#    fx_rotor2 =  loads2[:, 0]*np.transpose(np.cos(62*time1))[0]+loads2[:, 1]*np.transpose(np.sin(62*time1))[0]
#    
#    plt.plot(time1, fx_real_rotor1, label = "ref_propeller")
#    plt.plot(time4, loads4[:, 0], linestyle=":", label = "ref_rotor")
##    plt.plot(time4, loads5[:, 5], label = "inertial")
#    plt.legend()