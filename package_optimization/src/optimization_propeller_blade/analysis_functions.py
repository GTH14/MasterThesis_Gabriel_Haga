import numpy as np
import matplotlib.pyplot as plt
from time import sleep
import csv
import json
import inspect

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
        pressure = np.array(pressure)
        pressure = pressure[1:]
        chords = np.array(chords)
        chords = chords[1:]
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

def calculate_sec_loads(file_name):
    pressures, chords = read_pressure_dist_csv(file_name)
    eta_interp = np.linspace(np.pi, 2*np.pi, 20)
    chord_dist_interp = 1/2*(1+np.cos(eta_interp))
#    print(chord_dist_interp)1
    
    chord = np.array(chords[1:])
    chord_min = np.min(chord)
    chord_length = np.max(chord)-chord_min
    chord -= chord_min
#    chord /= chord_length
    chord = chord_length-chord
#    print(chord)
    
    chord = chord.astype(np.float64)
    pressures = pressures.astype(np.float64)
    index_upper = np.arange(1, len(chord), 2)
    index_lower = np.arange(0, len(chord), 2)
    
    chord_upper = np.flip(chord[index_upper])
    chord_lower = np.flip(chord[index_lower])
    
    pressures_upper = np.flip(np.array(pressures[index_upper]))
    pressures_lower = np.flip(np.array(pressures[index_lower]))
    
    pressures_upper_interp = np.interp(chord_dist_interp, chord_upper, pressures_upper) 
    pressures_lower_interp = np.interp(chord_dist_interp, chord_lower, pressures_lower) 
    
    diff_pressure = pressures_lower_interp - pressures_upper_interp
#        print(diff_cp)
    diff_chord = np.diff(chord_dist_interp)
#    print(diff_pressure[:-1])
#    print(diff_pressure[1:])
    trapezoid_areas = diff_chord*(diff_pressure[:-1] + diff_pressure[1:])/2
#    print(trapezoid_areas)
    sec_lift = np.sum(trapezoid_areas)
#    plt.figure(1)
#    plt.plot(chord_upper, pressures_upper)
#    plt.plot(chord_lower, pressures_lower)
#    plt.show()
#    sleep(2)
#    plt.close(1)
    return sec_lift
def make_json_serializable(obj):
    """Recursively convert objects to JSON-serializable formats."""
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {k: make_json_serializable(v) for k, v in obj.items()}
    elif isinstance(obj, (list, tuple)):
        return [make_json_serializable(v) for v in obj]
    else:
        return obj

def save_vars(fname, *args):
    d = {}
    caller_vars = inspect.stack()[1].frame.f_locals
    for arg in args:
        if arg in caller_vars:
            val = caller_vars[arg]
            d[arg] = make_json_serializable(val)
    with open(fname, 'w') as f:
        json.dump(d, f, indent=2)

def load_vars(fname):
    caller_vars = inspect.stack()[1].frame.f_locals
    with open(fname, 'r') as f:
        d = json.loads(f.read())
    for k,v in d.items():
        caller_vars[k] = v

if __name__ == "__main__":
    angles = np.array([0, 10, 20 , 30, 40, 50, 60 ,70, 80, 90, 100, 110, 120,
                       130, 140, 150, 160, 170, 180, 190, 200, 210, 220,
                       230, 240, 250, 260, 270, 280, 290, 300, 310, 320,
                       330, 340, 350])
    radial_positions =np.array([0.2    , 0.31875, 0.4375 , 0.55625, 0.675  , 0.79375, 0.9125 ,
       1.03125, 1.15   , 1.26875, 1.3875 , 1.50625, 1.625  , 1.74375,
       1.8625 , 1.98125, 2.1    ])
    
    lift_dist = np.zeros((len(angles), len(radial_positions)))
    
    # base_file_name = "/home/HT/ge92sos/Results/03_Optimization/2025-05-09__14_44_49_analysis_results/pressure_dists/pressure_dist_"
    # base_file_name = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/Pressure_dists_no_swept/pressure_dist_no_swept_"
    
    radius = 2.3
    rho = 1.225
    rot_rate = 62
    numerator_thrust = (1/2*rho*np.pi*radius**4*rot_rate**2)
    numerator_power = (1/2*rho*np.pi*radius**5*rot_rate**3)
    loads,times = load_extract("Z:/TUM-PC/MasterThesis/03_Optimization_results/02_Optimal_anhedral_lim/01_Max_thrust_Min_vibe/Optimal_solution_anhedral_zero_twist_param_thrust__post/post_dat_loads_base.dat")
    
    mean_thrust = np.mean(loads[:, 2])
    power = -np.mean(loads[:, 5])*rot_rate
    coeff_thrust = mean_thrust/numerator_thrust
    coeff_power = power/(1/2*rho*np.pi*radius**5*rot_rate**3)
    amplitude_fx = np.max(loads[:,0])-np.min(loads[:,0])
    amplitude_fy = np.max(loads[:,1])-np.min(loads[:,1])
    amplitude_fz = np.max(loads[:,2])-np.min(loads[:,2])
    amplitude_mx = np.max(loads[:,3])-np.min(loads[:,3])
    amplitude_my = np.max(loads[:,4])-np.min(loads[:,4])
    amplitude_mz = np.max(loads[:,5])-np.min(loads[:,5])
    
    vibration_index = (np.sqrt((amplitude_fx)**2 + (amplitude_fy)**2 + 
                            (amplitude_fz)**2)/mean_thrust
                + 1/radius*np.sqrt((amplitude_mx)**2 +
                        (amplitude_my)**2 + (amplitude_mz)**2)/mean_thrust)
    
    print(coeff_thrust)
    print(coeff_power)
    print(vibration_index)
    
    
#     for index_rad, radial_pos in enumerate(radial_positions):
#         for index_angle, angle in enumerate(angles):
#             file_name = base_file_name + f"{radial_pos:0.3f}m_{angle:04d}deg.csv"
            
#             lift_dist[index_angle, index_rad] = calculate_sec_loads(file_name)
#             if abs(lift_dist[index_angle, index_rad]) > 100000:
#                 lift_dist[index_angle, index_rad] = 0
            
#     radial_pos_mesh, angles_mesh = np.meshgrid(radial_positions, angles)
    
#     #    fig = plt.figure(figsize = (12,4))
#     #    
# #    ax = fig.add_subplot(121, projection='polar')
# #    
#     fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))
#     # ax.scatter(radial_pos_mesh, angles_mesh, lift_dist)
    

#     x = radial_pos_mesh*np.cos(np.radians(angles_mesh))
#     y = radial_pos_mesh*np.sin(np.radians(angles_mesh))
#     cax = ax.contourf(np.radians(angles_mesh), radial_pos_mesh, lift_dist, cmap = 'jet',vmin=-2009, vmax=14000)
#     cbar = fig.colorbar(cax, ax=ax)
#     fig.show()
#     fig.savefig("C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/Optimal_solution_no_swept_post/polar_plot_sec_lift_limited_2.png")
    
#    file1 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base.dat"
#    file2 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base_ref_rotor_01.dat"
#    file3 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base_ref_propeller.dat"
#    file4 = "/scratch/ge92sos/Results/03_Optimization/2025-04-09__14_11_29_optimization_results/Post/post_dat_loads_base_ref_rotor.dat"
#    
#    loads1, time1 = load_extract(file1, start_index=200)
#    loads2, time2 = load_extract(file2, start_index=200)
#    loads3, time3 = load_extract(file3, start_index=200)
#    loads4, time4 = load_extract(file4, start_index=200)
#    
#    plt.figure(1)
#    plt.plot(time1, loads1[:, 0], linestyle="--", label = "ref_MovBody00")
#    plt.plot(time2, loads2[:, 0], linestyle=":", label = "ref_rotor_01")
#    plt.plot(time3, loads3[:, 0], linestyle=":", label = "ref_propeller")
#    plt.plot(time4, loads4[:, 0], label = "ref_rotor")
#    plt.legend()
#    plt.figure(2)
#    plt.plot(time1, loads1[:, 1], linestyle="--", label = "ref_MovBody00")
#    plt.plot(time2, loads2[:, 1], linestyle=":", label = "ref_rotor_01")
#    plt.plot(time3, loads3[:, 1], linestyle=":", label = "ref_propeller")
#    plt.plot(time4, loads4[:, 1], label = "ref_rotor")
#    plt.legend()
#    plt.figure(3)
#    plt.plot(time1, loads1[:, 2], linestyle="--", label = "ref_MovBody00")
#    plt.plot(time2, loads2[:, 2], linestyle=":", label = "ref_rotor_01")
#    plt.plot(time3, loads3[:, 2], linestyle=":", label = "ref_propeller")
#    plt.plot(time4, loads4[:, 2], label = "ref_rotor")
#    plt.legend()
#    plt.figure(4)
#    plt.plot(time1, loads1[:, 3], linestyle="--", label = "ref_MovBody00")
#    plt.plot(time2, loads2[:, 3], linestyle=":", label = "ref_rotor_01")
#    plt.plot(time3, loads3[:, 3], linestyle=":", label = "ref_propeller")
#    plt.plot(time4, loads4[:, 3], label = "ref_rotor")
#    plt.legend()
#    plt.figure(5)
#    plt.plot(time1, loads1[:, 4], linestyle="--", label = "ref_MovBody00")
#    plt.plot(time2, loads2[:, 4], linestyle=":", label = "ref_rotor_01")
#    plt.plot(time3, loads3[:, 4], linestyle=":", label = "ref_propeller")
#    plt.plot(time4, loads4[:, 4], label = "ref_rotor")
#    plt.legend()
#    plt.figure(6)
#    plt.plot(time1, loads1[:, 5], linestyle="--", label = "ref_MovBody00")
#    plt.plot(time2, loads2[:, 5], linestyle=":", label = "ref_rotor_01")
#    plt.plot(time3, loads3[:, 5], linestyle=":", label = "ref_propeller")
#    plt.plot(time4, loads4[:, 5], label = "ref_rotor")
#    plt.legend()