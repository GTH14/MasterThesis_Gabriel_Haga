import matplotlib.pyplot as plt
import numpy as np
from optimization_propeller_blade import read_pressure_dist_csv, load_extract, read_loads_data_csv

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 10
})

#collective_pitch_angle = 12
step_angle = 5
init_step = 288
rpm = 6000
rot_rate = rpm/60*2*np.pi
rho = 1.225
vel_inf = 20
P0 = 101325.0
pos_radial = 0.07725
angles = np.array([0, 45, 90, 135, 180, 225, 270, 315])
#angles = np.array([0,45,90,135,180])
file_name_std = "C:/Users/hagag/TUM/MA/11TestingAerodynamic/propeller_Yang_results/pressure_dist_no_twist_"
file_name_data_std = "C:/Users/hagag/TUM/MA/11TestingAerodynamic/Yang_pressure_data/Yang_CP_azimuth_"
save_fig_path = "C:/Users/hagag/TUM/MA/20_Results/02_Aerodynamic_studies/"
counter = 0
chord_at_75_radial = 0.016
#
## =============================================================================
## Pressure distribution comparison
## =============================================================================
# fig, ax = plt.subplots(4, 2, figsize=(10, 18))
# ax = ax.flatten()
for angle in angles:
#    step = 
    save_fig_name = save_fig_path + f"pressure_distribution_{angle}deg.pdf"
    file_name = file_name_std + f"{angle:04d}.csv"
    file_cfd_data_lower = file_name_data_std + f"{angle:03d}_lower.csv"
    file_cfd_data_upper = file_name_data_std + f"{angle:03d}_upper.csv"
    
    pressure_dist, chord_dist = read_pressure_dist_csv(file_name)
    cp_cfd_lower, chord_cfd_lower = read_pressure_dist_csv(file_cfd_data_lower)
    cp_cfd_upper, chord_cfd_upper = read_pressure_dist_csv(file_cfd_data_upper)
#    index_upper = np.concatenate((np.arange(0, int(len(chord_dist)/2)-1 , 2), np.arange(int(len(chord_dist)/2)-2, len(chord_dist), 2)))
#    index_lower =  np.concatenate((np.arange(1, int(len(chord_dist)/2)-3 , 2), np.arange(int(len(chord_dist)/2)-1, len(chord_dist), 2)))
    
    index_upper = np.arange(1, len(chord_dist) , 2)
    index_lower = np.arange(0, len(chord_dist) , 2)
    chord_upper = (-chord_dist[index_upper]-min(-chord_dist))/(chord_at_75_radial)
    pressure_upper = pressure_dist[index_upper]
    chord_lower = (-chord_dist[index_lower]-min(-chord_dist))/(chord_at_75_radial)
    pressure_lower = pressure_dist[index_lower]
    
    cp_lower = (pressure_lower-P0)/(1/2*rho*(rot_rate*pos_radial)**2)
    cp_upper = (pressure_upper-P0)/(1/2*rho*(rot_rate*pos_radial)**2)
    # ax = plt.axes
    fig, ax =  plt.subplots()
    ax.plot(chord_upper, cp_upper, label = r"DUST results", color = "b")
    ax.plot(chord_lower, cp_lower, color = "b")
    ax.plot(chord_cfd_upper, cp_cfd_upper, label = r"CFD results",color = "r", linestyle="--")
    ax.plot(chord_cfd_lower, cp_cfd_lower, color = "r", linestyle="--")
    
    ax.set_title(rf"Pressure distribution for {angle} deg at $r/R = 0.75$")
    ax.set_xlabel(rf"x/c $[-]$")
    ax.set_ylabel(rf"$C_p \ [-]$")
    
    ax.legend()
    ax.set_ylim([-7,3])
    ax.grid(True)
    fig.savefig(save_fig_name, backend = 'pgf')
    counter+=1
# fig.suptitle(r"\textbf{Pressure distribution at }$r/R = 0.75$", fontsize=16)
plt.show()
    
# # =============================================================================
# #     Thrust coefficient comparison
# # =============================================================================
# file_experimental_thrust = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/Yang_Thrust_data/CT_azimuth_experimental.csv"
# file_CFD_thrust = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/Yang_Thrust_data/CT_azimuth_CFD.csv"
# file_thrust = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/Yang_Thrust_data/post_dat_loads_base_refined.dat"
# file_thrust1 = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/Yang_Thrust_data/post_dat_loads_base.dat"
# #file_thrust1 = "/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/post_dat_loads_base.csv"
# loads, times = load_extract(file_thrust, start_index = 216)
# loads1, times1 = load_extract(file_thrust1, start_index = 216)
# loads_experimental, azimuth_experimental = read_loads_data_csv(file_experimental_thrust)
# loads_CFD, azimuth_CFD = read_loads_data_csv(file_CFD_thrust)


# rps = rpm/60
# thrust = loads[:, 2]/(rho*np.pi*0.103**4*rps**2)
# thrust1 = loads1[:, 2]/(rho*np.pi*0.103**4*rot_rate**2)
# thrust_new = loads[:, 2]*np.cos(-10*np.pi/180) + loads[:, 0]*np.sin(-10*np.pi/180)
# x_force = loads[:, 0]
# thrust_new /= (rho*np.pi*0.103**4*rot_rate**2)
# plt.figure(100)
# plt.plot(times*360*rps-3*360, thrust)
# plt.plot(times*360*rps-3*360, thrust1)
# plt.plot(azimuth_experimental, loads_experimental)
# plt.plot(azimuth_CFD, loads_CFD)
#plt.plot(times1*360*rps-3*360, loads[:, 2]*np.cos(-10*np.pi/180) + loads[:, 0]*np.sin(-10*np.pi/180))