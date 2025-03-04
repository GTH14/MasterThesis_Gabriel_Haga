import csv
import matplotlib.pyplot as plt
import numpy as np
import scipy.interpolate as interp
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []
file_name = "/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/Pressure_dist_1250RPM_new.csv"
radius = 0.64
rot_rate = 130.89969389957471
rho = 1.225
P0 = 101325.0
data_caradonna = np.array([[0.00, -0.9467],[0.03, 0.5042],[0.12, 0.4833], [0.26, 0.3894],
                  [0.47, 0.2641], [0.69, 0.1388], [0.83, 0.0449], [0.04, 0.06577],
                  [0.20, 0.2954], [0.45, 0.2014], [0.69, 0.09708], [0.85, 0.03446]])
with open(file_name, newline='') as csvfile:
    file = csv.reader(csvfile,delimiter=',')
    pressure = list([list(map(tryFloat, line)) for line in file])
    pressure = np.array(pressure[2:])
    chord = pressure[:, 0]
    chord_min = np.min(chord)
    chord_length = np.max(chord)-chord_min
    chord -= chord_min
    chord /= chord_length
    chord = 1-chord
    cp = (pressure[:, 1]-P0)/(1/2*rho*(radius*rot_rate)**2)
#    pressure = (np.array(pressure)-101325)/((np.max(pressure)-101325))
#    zeta = np.linspace(0, 2*np.pi, len(pressure)+1)
#    chord = 1/2*(1+np.cos(zeta))
#    chord = chord[1:]
##    
    plt.figure(1)
    plt.scatter(chord, cp)
    plt.scatter(data_caradonna[:,0], -data_caradonna[:, 1])
    plt.gca().invert_yaxis()
    
    chord_caradonna_upper = data_caradonna[0:7,0]
    chord_caradonna_lower = data_caradonna[7:, 0]
    index_upper = np.arange(0, len(chord), 2)
    index_lower = np.arange(1, len(chord), 2)
    
    chord_upper = np.flip(chord[index_upper])
    chord_lower = np.flip(chord[index_lower])
    
    cp_upper = np.flip(cp[index_upper])
    cp_lower = np.flip(cp[index_lower])
    
    
    cp_interp_upper = np.interp(chord_caradonna_upper, chord_upper, cp_upper)
    cp_interp_lower = np.interp(chord_caradonna_lower, chord_lower, cp_lower)
    
    err_upper = abs(cp_interp_upper+data_caradonna[0:7,1])
    err_lower = abs(cp_interp_lower+data_caradonna[7:,1])
    
    plt.figure(2)
#    plt.plot(chord_caradonna_upper, err_upper)
#    plt.plot(chord_caradonna_lower, err_lower)
    plt.scatter(chord_caradonna_upper, cp_interp_upper)
    plt.scatter(chord_caradonna_lower, cp_interp_lower)
    plt.scatter(chord_caradonna_upper, -data_caradonna[0:7,1])
    plt.scatter(chord_caradonna_lower, -data_caradonna[7:,1])
#    plt.gca().invert_yaxis()
#    plt.Axes.set_ylim([-1, 1.5])
#    plt.gca().invert_yaxis()
#    plt.axis('equal')