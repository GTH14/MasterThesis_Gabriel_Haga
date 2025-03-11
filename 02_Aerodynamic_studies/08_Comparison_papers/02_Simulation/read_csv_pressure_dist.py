import csv
import matplotlib.pyplot as plt
import numpy as np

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


rot_rate = 1250/60*2*np.pi
rho = 1.225
P0 = 101325.0
data_caradonna50_upper = np.array([[0.00, -0.9467],[0.03, 0.5042],[0.12, 0.4833], [0.26, 0.3894],
                  [0.47, 0.2641], [0.69, 0.1388], [0.83, 0.0449]])
data_caradonna50_lower = np.array([[0.04, 0.06577], [0.20, 0.2954], [0.45, 0.2014], [0.69, 0.09708], 
                                   [0.85, 0.03446]])
    
data_caradonna68_upper = np.array([[0.02, 0.4849],[0.06, 0.5567],[0.10, 0.5627], 
                                   [0.15, 0.5148],[0.19, 0.4909], [0.23, 0.4550],
                                   [0.29, 0.4190], [0.33, 0.3891], [0.39, 0.3113], 
                                   [0.44, 0.2933], [0.52, 0.2395], [0.61, 0.1736],
                                   [0.73, 0.1257], [0.80, 0.06586]])
data_caradonna68_lower = np.array([[0.00, -0.6884],[0.07, 0.08122],[0.18, 0.3123],
                                   [0.28, 0.3011], [0.38, 0.2588], [0.51, 0.1996], 
                                   [0.57, 0.1638],[0.79, 0.03248]])
    
data_caradonna80_upper = np.array([[0.0, -0.2270],[0.01, 0.3191],[0.04, 0.6859], 
                                   [0.07, 0.5858],[0.09, 0.5984], [0.13, 0.5608],
                                   [0.17, 0.5400], [0.21, 0.5025], [0.24, 0.4650], 
                                   [0.30, 0.3983], [0.35, 0.3607], [0.42, 0.3149],
                                   [0.50, 0.2565], [0.56, 0.2190], [0.65, 0.1606],
                                   [0.76, 0.08561], [0.90, -0.03528]])
data_caradonna80_lower = np.array([[0.01, -0.2104],[0.02, 0.09781],[0.11, 0.2649],
                                   [0.14, 0.3066], [0.24, 0.2982], [0.34, 0.2690], 
                                   [0.57, 0.1648], [0.74, 0.08144], [0.90, -0.02278]])

data_caradonna89_upper = np.array([[0.01, 0.4569],[0.03, 0.6444],[0.04, 0.6267], 
                                   [0.06, 0.6232],[0.10, 0.5949], [0.13, 0.5666],
                                   [0.17, 0.5383], [0.21, 0.4923], [0.26, 0.4251], 
                                   [0.30, 0.3791], [0.35, 0.3190], [0.42, 0.2836],
                                   [0.47, 0.2553], [0.52, 0.2058], [0.65, 0.1245],
                                   [0.73, 0.08202], [0.80, 0.03251], [0.87, -0.02055]])
data_caradonna89_lower = np.array([[0.01, -0.3813],[0.04, -.009944],[0.14, 0.2306],
                                   [0.28, 0.2341], [0.57, 0.1139], [0.69, 0.06788], 
                                   [0.79, 0.01482],[0.90, -0.05238]])

data_caradonna96_upper = np.array([[0.00, -0.8672],[0.02, 0.7181],[0.07, 0.6799], 
                                   [0.12, 0.5682],[0.15, 0.5268], [0.19, 0.4693],
                                   [0.23, 0.4024], [0.29, 0.3322], [0.33, 0.2971], 
                                   [0.39, 0.2556], [0.44, 0.2365], [0.50, 0.2078],
                                   [0.61, 0.1504], [0.69, 0.1089], [0.76, 0.07062],
                                   [0.90, -0.02507]])
data_caradonna96_lower = np.array([[0.00, -0.9214],[0.07, 0.07062],[0.16, 0.2110],
                                   [0.24, 0.2301], [0.39, 0.1823], [0.63, 0.09933], 
                                   [0.74, 0.06105],[0.85, 0.02596]])

##
#data_caradonna50_upper = np.array([
#    [0.00, -0.3253E+00], [0.03,  0.1366E+01], [0.12,  0.8542E+00],
#    [0.26,  0.5933E+00], [0.47,  0.3741E+00], [0.69,  0.2175E+00],
#    [0.83,  0.1026E+00]
#])
#
#data_caradonna50_lower = np.array([
#    [0.04, -0.3775E+00], [0.20,  0.8177E-01], [0.45,  0.7136E-01],
#    [0.69,  0.5047E-01], [0.85,  0.1914E-01]
#])
#
#data_caradonna68_upper = np.array([
#    [0.02, 0.1724E+01], [0.06, 0.1337E+01], [0.10, 0.1037E+01],
#    [0.15, 0.8700E+00], [0.19, 0.7981E+00], [0.23, 0.7203E+00],
#    [0.29, 0.6365E+00], [0.33, 0.5825E+00], [0.39, 0.4689E+00],
#    [0.44, 0.4389E+00], [0.52, 0.3551E+00], [0.61, 0.3551E+00],
#    [0.73, 0.1635E+00], [0.80, 0.9769E-01]
#])
#
#data_caradonna68_lower = np.array([
#    [0.00, -0.9440E+00], [0.07, -0.7343E+00], [0.18, 0.2111E-01],
#    [0.28, 0.8312E-01], [0.38, 0.9017E-01], [0.51, 0.1000E+00],
#    [0.57, 0.7854E-01], [0.79, -0.4495E-03]
#])
#
#data_caradonna80_upper = np.array([
#    [0.00, 0.1529E+01], [0.01, 0.2004E+01], [0.04, 0.1683E+01],
#    [0.07, 0.1320E+01], [0.09, 0.1158E+01], [0.13, 0.9952E+00],
#    [0.17, 0.9285E+00], [0.21, 0.8242E+00], [0.24, 0.7367E+00], 
#    [0.30, 0.6074E+00], [0.35, 0.5449E+00], [0.42, 0.4615E+00],
#    [0.50, 0.3740E+00], [0.56, 0.3114E+00], [0.65, 0.2239E+00], 
#    [0.76, 0.1280E+00], [0.90, -0.1375E-01]
#])
#
#data_caradonna80_lower = np.array([
#    [0.01, -0.8518E+00], [0.02, -0.7058E+00], [0.11, -0.1430E+00],
#    [0.14, -0.4711E-01], [0.24, 0.4462E-01], [0.34, 0.8630E-01],
#    [0.57, 0.8213E-01], [0.74, 0.5712E-01], [0.90, -0.9588E-02]
#])
#
#data_caradonna89_upper = np.array([
#    [0.01, 0.2208E+01], [0.03, 0.1854E+01], [0.04, 0.1642E+01], 
#    [0.06, 0.1409E+01], [0.10, 0.1090E+01], [0.13, 0.9971E+00],
#    [0.17, 0.8639E+00], [0.21, 0.7507E+00], [0.26, 0.6198E+00], 
#    [0.30, 0.5597E+00], [0.35, 0.4677E+00], [0.42, 0.3970E+00], 
#    [0.47, 0.3474E+00], [0.52, 0.2838E+00], [0.65, 0.1776E+00],
#    [0.73, 0.1104E+00], [0.80, 0.5735E-01], [0.87, -0.6327E-02]
#])
#
#data_caradonna89_lower = np.array([
#    [0.01, -0.9438E+00], [0.04, -0.5900E+00], [0.14, -0.1195E+00],
#    [0.28, 0.2905E-01], [0.45, 0.5382E-01], [0.57, 0.4320E-01],
#    [0.69, 0.2551E-01], [0.79, -0.2789E-02], [0.90, -0.4524E-01]
#])
#
#data_caradonna96_upper = np.array([
#    [0.00, 0.3267E-01], [0.02, 0.1720E+01], [0.07, 0.1193E+01], 
#    [0.12, 0.8616E+00], [0.15, 0.7754E+00], [0.19, 0.6637E+00], 
#    [0.23, 0.5617E+00], [0.29, 0.4723E+00], [0.33, 0.4117E+00], 
#    [0.39, 0.3575E+00], [0.44, 0.3256E+00], [0.50, 0.2937E+00], 
#    [0.61, 0.2267E+00], [0.69, 0.1788E+00], [0.76, 0.1437E+00], 
#    [0.90, 0.3207E-01]
#])
#
#data_caradonna96_lower = np.array([
#    [0.00, -0.1021E+01], [0.07, -0.2902E+00], [0.16, -0.1599E-03], 
#    [0.24, 0.6078E-01], [0.39, 0.7673E-01], [0.51, 0.7035E-01], 
#    [0.63, 0.6078E-01], [0.74, 0.4802E-01], [0.85, 0.2568E-01]
#])


data_caradonna_upper = (data_caradonna50_upper, data_caradonna68_upper, 
                        data_caradonna80_upper, data_caradonna89_upper, data_caradonna96_upper)
data_caradonna_lower = (data_caradonna50_lower, data_caradonna68_lower, 
                        data_caradonna80_lower, data_caradonna89_lower, data_caradonna96_lower)
pos_radius_vector = [0.635, 0.81788, 0.9398, 1.03124, 1.10236]
pos_radius_normalized = [0.50, 0.68, 0.80, 0.89, 0.96]
file_name_std = "/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/Pressure_dist_5deg_1250RPM_pos_"

save_dir = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/Caradonna_Tung_plots/"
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
        
        index_upper = np.arange(0, len(chord), 2)
        index_lower = np.arange(1, len(chord), 2)
        
        chord_upper = np.flip(chord[index_upper])
        chord_lower = np.flip(chord[index_lower])
        
        cp_upper = np.flip(cp[index_upper])
        cp_lower = np.flip(cp[index_lower])
    #    pressure = (np.array(pressure)-101325)/((np.max(pressure)-101325))
    #    zeta = np.linspace(0, 2*np.pi, len(pressure)+1)
    #    chord = 1/2*(1+np.cos(zeta))
    #    chord = chord[1:]
    ##   
        fig, ax = plt.subplots(figsize=(args.width, args.height))
        #fig.canvas.manager.window.wm_geometry(f"{args.figwidth}x{args.figheight}")
        ax.plot(chord_upper, cp_upper, label=r"DUST", color='blue')
        ax.plot(chord_lower, cp_lower, color='blue')
        ax.scatter(data_caradonna_upper[index][:,0], -data_caradonna_upper[index][:, 1], label=r"Experimental", color='red')
        ax.scatter(data_caradonna_lower[index][:,0], -data_caradonna_lower[index][:, 1], color='red')
        fig.gca().invert_yaxis()
        ax.set_title(r"Plot of $C_p$ distributions at"+f" {pos_radius_normalized[index]} r/R")
        ax.set_xlabel(r"$x/C$ [-]")
        ax.set_ylabel(r"$C_p$ [-]")
        ax.legend()
        ax.grid(True)
#        plt.show()
        
        fig_name = f"plot_5deg_1250RPM_at_{int(100*pos_radius_normalized[index])}.pdf"
        plt.savefig(save_dir+fig_name)
        # plt.figure(index)
        # plt.scatter(chord, cp)
        # plt.scatter(data_caradonna[:,0], -data_caradonna[:, 1])
        # plt.gca().invert_yaxis()
        
        chord_caradonna_upper = data_caradonna_upper[index][:,0]
        chord_caradonna_lower = data_caradonna_lower[index][:,0]
        
        
        cp_interp_upper = np.interp(chord_caradonna_upper, chord_upper, cp_upper)
        cp_interp_lower = np.interp(chord_caradonna_lower, chord_lower, cp_lower)
        
        err_upper = abs(cp_interp_upper+data_caradonna_upper[index][:,1])
        err_lower = abs(cp_interp_lower+data_caradonna_lower[index][:,1])
        
        
        # plt.figure(index+len(pos_radius_vector)+1)
    #    plt.plot(chord_caradonna_upper, err_upper)
    #    plt.plot(chord_caradonna_lower, err_lower)
#         plt.scatter(chord_caradonna_upper, cp_interp_upper)
#         plt.scatter(chord_caradonna_lower, cp_interp_lower)
#         plt.scatter(chord_caradonna_upper, -data_caradonna[0:7,1])
#         plt.scatter(chord_caradonna_lower, -data_caradonna[7:,1])
    #    plt.gca().invert_yaxis()
    #    plt.Axes.set_ylim([-1, 1.5])
    #    plt.gca().invert_yaxis()
    #    plt.axis('equal')
    
# plt.show()
