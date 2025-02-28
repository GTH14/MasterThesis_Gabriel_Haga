import csv
import matplotlib.pyplot as plt
import numpy as np
def tryFloat(text):
    """Returns either the float(text) or text itself."""
    try:
        return float(text)
    except:
        return []
file_name = "/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/Pressure_dist_1250RPM.csv"
with open(file_name, newline='') as csvfile:
    file = csv.reader(csvfile,delimiter=',')
    pressure = list([tryFloat(line[1]) for line in file])
    pressure = pressure[1:]
    pressure = (np.array(pressure)-101325)/((np.max(pressure)-101325))
    zeta = np.linspace(0, 2*np.pi, len(pressure)+1)
    chord = 1/2*(1+np.cos(zeta))
    chord = chord[1:]
    
    plt.figure(1)
    plt.plot(chord, pressure)
    plt.gca().invert_yaxis()
    plt.Axes.set_ylim([-0.5,0.5])
#    plt.gca().invert_yaxis()