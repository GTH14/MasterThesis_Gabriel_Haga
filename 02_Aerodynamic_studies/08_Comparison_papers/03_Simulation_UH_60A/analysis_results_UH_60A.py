import csv
import matplotlib.pyplot as plt
import numpy as np
import os
import argparse
# Enable LaTeX formatting in plots
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 14
})

def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []

free_stream = 55.23622219464493
rot_rate = 258/60*2*np.pi
rho = 1.225
P0 = 101325.0
radial_pos = 7.0737831

step_angle = 3
angles = np.arange(0, 363, 3)
folder = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/UH_60A_Results"
std_filename = "pressure_dist_"


# =============================================================================
# Determine the normal vector to the surface blade
# =============================================================================
#file_normal = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/UH_60A_Forward_flight_input/UH_60A_blade_meshrr.dat"
#with open(file_normal, 'r') as normal_data:
#    normal_data = normal_data.read().splitlines(True)
#    normal_vectors = []
#    areas = []
#    old_xyz = list(map(tryFloat, normal_data[732].strip().split()))
#    for index, line in enumerate(normal_data[733:793]):
#        xyz = list(map(tryFloat, line.strip().split()))
#        angle = np.arctan((xyz[2] - old_xyz[2])/(xyz[0] - old_xyz[0]))
#        normal_vectors.append(np.array([np.cos(angle+np.pi/2), np.sin(angle+np.pi/2)]))
#        areas.append(np.sqrt((xyz[2] - old_xyz[2])**2 + (xyz[0] - old_xyz[0])**2)/0.525)
#        old_xyz = xyz
eta = np.linspace(0, 2*np.pi, 63)
chord_dist = 1/2*(1+np.cos(eta))
ind_zero = np.argwhere(chord_dist==0)[0][0]
chord_lower = chord_dist[:ind_zero]
chord_lower = chord_lower[::-1]
chord_upper = chord_dist[ind_zero:]
free_stream = 55.23622219464493
eta_interp = np.linspace(np.pi, 2*np.pi, 100)
chord_dist_interp = 1/2*(1+np.cos(eta_interp))
cl = []
counter = 1
for angle in angles:
    current_filename = os.path.join(folder, std_filename+f"{int(angle):03d}deg.csv")
    with open(current_filename, 'r') as csvfile:
        file = csv.reader(csvfile,delimiter=',')
        pressure = []
        chords = []
        for line in file:
            pressure.append(tryFloat(line[1][:12]))
            chords.append(tryFloat(line[0]))
        pressure = np.array(pressure[1:])
        chord = np.array(chords[1:])
        chord_min = np.min(chord)
        chord_length = np.max(chord)-chord_min
        chord -= chord_min
        chord /= chord_length
        chord = 1-chord
        vel = radial_pos*rot_rate + free_stream*np.sin(angle*np.pi/180)
        cp = (pressure-P0)/(1/2*rho*(vel)**2)
        
        index_upper = np.arange(1, len(chord), 2)
        index_lower = np.arange(0, len(chord), 2)
        
        chord_upper = np.flip(chord[index_upper])
        chord_lower = np.flip(chord[index_lower])
        
        cp_upper = np.flip(cp[index_upper])
        cp_lower = np.flip(cp[index_lower])

        cp_lower_interp = np.interp(chord_dist_interp, chord_lower, cp_lower) 
        cp_upper_interp = np.interp(chord_dist_interp, chord_upper, cp_upper) 
        print("cp_lower: ", cp_lower_interp)
        print("cp_upper: ", cp_upper_interp)
        diff_cp = cp_lower_interp - cp_upper_interp
#        print(diff_cp)
        diff_chord = np.diff(chord_dist_interp)
        trapezoid_areas = diff_chord*(diff_cp[:-1] + diff_cp[1:])/2
#        print(trapezoid_areas)
#        print(np.sum(trapezoid_areas))
        cl.append(np.sum(trapezoid_areas))
        counter+=1
        
base_results_file = os.path.join(folder, "UH-60A_section_ift_coeff.csv")
with open(base_results_file, 'r') as base_results_f:
    base_results_f = csv.reader(base_results_f,delimiter=',')
    base_results = list([list(map(tryFloat, line)) for line in base_results_f])
    base_results = np.array(base_results[1:])
plt.figure(1)
plt.plot(chord_upper, cp_upper, label = "upper")
plt.plot(chord_lower, cp_lower, label = "lower")
plt.legend()
plt.figure(300)
plt.scatter(base_results[:, 0], base_results[:,1])
plt.plot(angles, cl)

        