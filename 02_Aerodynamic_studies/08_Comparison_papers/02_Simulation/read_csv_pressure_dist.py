import csv
import matplotlib.pyplot as plt
import numpy as np
import scipy.interpolate as interp
import argparse

# Parse command-line arguments for window size
parser = argparse.ArgumentParser(description="Plot a graph with LaTeX-formatted titles and labels.")
parser.add_argument("--width", type=int, default=8, help="Width of the plot window (in inches)")
parser.add_argument("--height", type=int, default=6, help="Height of the plot window (in inches)")
parser.add_argument("--figwidth", type=int, default=800, help="Width of the figure window (in pixels)")
parser.add_argument("--figheight", type=int, default=600, help="Height of the figure window (in pixels)")
args = parser.parse_args()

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
    

rot_rate = 130.89969389957471
rho = 1.225
P0 = 101325.0
data_caradonna = np.array([[0.00, -0.9467],[0.03, 0.5042],[0.12, 0.4833], [0.26, 0.3894],
                  [0.47, 0.2641], [0.69, 0.1388], [0.83, 0.0449], [0.04, 0.06577],
                  [0.20, 0.2954], [0.45, 0.2014], [0.69, 0.09708], [0.85, 0.03446]])
pos_radius_vector = [0.635, 0.81788, 0.9398, 1.03124, 1.10236]
file_name_std = "C:/Users/hagag/TUM/MA/master_thesis_gabriel_haga/02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/Pressure_dist_1250RPM_pos_"
for index in range(len(pos_radius_vector)):
    radius = pos_radius_vector[index]
    current_file_name = file_name_std+str(pos_radius_vector[index])+".csv"
    with open(current_file_name, newline='') as csvfile:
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
        fig, ax = plt.subplots(figsize=(args.width, args.height))
        fig.canvas.manager.window.wm_geometry(f"{args.figwidth}x{args.figheight}")
        ax.scatter(chord, cp, label=r"$y = \sin(x)$", color='blue')
        ax.scatter(data_caradonna[:,0], -data_caradonna[:, 1], label=r"$y = \sin(x)$", color='red')
        fig.gca().invert_yaxis()
        ax.set_title(r"\textbf{Plot of} $y = \sin(x)$ ")
        ax.set_xlabel(r"$x$ (radians)")
        ax.set_ylabel(r"$y$ (amplitude)")
        ax.legend()
        ax.grid(True)
        plt.show()
        
        # plt.figure(index)
        # plt.scatter(chord, cp)
        # plt.scatter(data_caradonna[:,0], -data_caradonna[:, 1])
        # plt.gca().invert_yaxis()
        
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
        
        # plt.figure(index+len(pos_radius_vector)+1)
    #    plt.plot(chord_caradonna_upper, err_upper)
    #    plt.plot(chord_caradonna_lower, err_lower)
        # plt.scatter(chord_caradonna_upper, cp_interp_upper)
        # plt.scatter(chord_caradonna_lower, cp_interp_lower)
        # plt.scatter(chord_caradonna_upper, -data_caradonna[0:7,1])
        # plt.scatter(chord_caradonna_lower, -data_caradonna[7:,1])
    #    plt.gca().invert_yaxis()
    #    plt.Axes.set_ylim([-1, 1.5])
    #    plt.gca().invert_yaxis()
    #    plt.axis('equal')
    
# plt.show()