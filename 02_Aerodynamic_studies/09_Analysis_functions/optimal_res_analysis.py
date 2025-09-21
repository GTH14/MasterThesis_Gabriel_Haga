import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import *
from optimization_propeller_blade import analysis_functions as af

plt.rcParams.update(plt.rcParamsDefault)
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 16
})

width = 8
height = 7 
angles = np.array([0, 10, 20 , 30, 40, 50, 60 ,70, 80, 90, 100, 110, 120,
                    130, 140, 150, 160, 170, 180, 190, 200, 210, 220,
                    230, 240, 250, 260, 270, 280, 290, 300, 310, 320,
                    330, 340, 350, 360])
radial_positions =np.array([0, 0.1, 0.2    , 0.31875, 0.4375 , 0.55625, 0.675  , 0.79375, 0.9125 ,
    1.03125, 1.15   , 1.26875, 1.3875 , 1.50625, 1.625  , 1.74375,
    1.8625 , 1.98125, 2.1])

lift_dist = np.nan*np.zeros((len(angles), len(radial_positions)))

# base_file_name = "/home/HT/ge92sos/Results/03_Optimization/2025-05-09__14_44_49_analysis_results/pressure_dists/pressure_dist_"
base_file_name = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/Individual2_untwisted_post/pressure_dists/pressure_dist_"
save_file_name = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/Images/02_Multi_02_untwisted_plot_sec_lift.pdf"


for index_rad, radial_pos in enumerate(radial_positions[2:]):
    for index_angle, angle in enumerate(angles):
        file_name = base_file_name + f"{radial_pos:0.3f}m_{angle:04d}deg.csv"
        
        lift_dist[index_angle, index_rad+2] = af.calculate_sec_loads(file_name)
        if abs(lift_dist[index_angle, index_rad+2]) > 100000:
            lift_dist[index_angle, index_rad+2] = 0
        
radial_pos_mesh, angles_mesh = np.meshgrid(radial_positions, angles)

#    fig = plt.figure(figsize = (12,4))
#    
#    ax = fig.add_subplot(121, projection='polar')
#    
fig, ax = plt.subplots(subplot_kw=dict(projection='polar'), figsize=(width, height))
# ax.scatter(radial_pos_mesh, angles_mesh, lift_dist)

# tick_list1 = [-2500, 0, 2500, 5000, 7500, 10000, 12500, 15000, 17500, 20000]
# tick_list = np.arange(-2500, 21000, 1250)

tick_list = [-3000, 0, 3000, 6000, 9000, 12000, 15000, 18000, 21000]
levels_list = np.arange(-3000, 22000, 1500)
x = radial_pos_mesh*np.cos(np.radians(angles_mesh))
y = radial_pos_mesh*np.sin(np.radians(angles_mesh))
cax = ax.contourf(np.radians(angles_mesh), radial_pos_mesh, lift_dist, cmap = 'jet', levels = levels_list)
# ax.set_ylim([0, 2])
ax.set_theta_offset(-np.pi/2)
ax.set_rlabel_position(113)
ax.set_yticks([0, 0.5, 1, 1.5, 2])
ax.set_xlabel(r"Azimuth $[^{\circ}]$")
# ax.yaxis.set_label_coords(x=0.9, y=10) 
plt.text(0.75, 0.54,r"$r \ [m]$", transform=ax.transAxes, rotation=23)
# ax.set_ylabel(r"$r \ [m]$")
# ax.set_ylabel(r"$r \ [m]$", rotation=22)
cbar = fig.colorbar(cax, ax=ax, ticks = tick_list)
cbar.set_label(r"\textbf{Lift} $\mathbf{[N/m]}$")

ax.set_title(r"\textbf{Lift distribution for the optimal solution}")


fig.savefig(save_file_name, backend = 'pgf')

# plt.show() 
# radius = 2.3
# rho = 1.225
# rot_rate = 62
# numerator_thrust = (1/2*rho*np.pi*radius**4*rot_rate**2)
# numerator_power = (1/2*rho*np.pi*radius**5*rot_rate**3)

# loads_opt,times_opt = af.load_extract("C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/Post_DEAP_bspline_minVibe_maxThrust/Post/post_dat_loads_base.dat")

# freq_opt = 1/(times_opt[1]-times_opt[0])
# freqs_opt, fft_loads_opt = periodogram(np.transpose(loads_opt), freq_opt)

# mean_thrust_opt = np.mean(loads_opt[:, 2])
# power_opt = -np.mean(loads_opt[:, 5])*rot_rate
# coeff_power_opt = power_opt/(1/2*rho*np.pi*radius**5*rot_rate**3)
# coeff_thrust_opt = mean_thrust_opt/numerator_thrust

# amplitude_fx_opt = np.max(loads_opt[:,0])-np.min(loads_opt[:,0])
# amplitude_fy_opt = np.max(loads_opt[:,1])-np.min(loads_opt[:,1])
# amplitude_fz_opt = np.max(loads_opt[:,2])-np.min(loads_opt[:,2])
# amplitude_mx_opt = np.max(loads_opt[:,3])-np.min(loads_opt[:,3])
# amplitude_my_opt = np.max(loads_opt[:,4])-np.min(loads_opt[:,4])
# amplitude_mz_opt = np.max(loads_opt[:,5])-np.min(loads_opt[:,5])

# vibration_index_opt = (np.sqrt((amplitude_fx_opt)**2 + (amplitude_fy_opt)**2 + 
#                         (amplitude_fz_opt)**2)/mean_thrust_opt
#             + 1/radius*np.sqrt((amplitude_mx_opt)**2 +
#                     (amplitude_my_opt)**2 + (amplitude_mz_opt)**2)/mean_thrust_opt)

# print(f"thrust coeff optimal: {coeff_thrust_opt}")
# print(f"power coeff optimal: {coeff_power_opt}")
# print(f"vibration index optimal: {vibration_index_opt}/n")

# loads_unswept,times_unswept = af.load_extract("C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/Optimal_solution_no_swept_thrust_post/post_dat_loads_base.dat")

# freq_unswept = 1/(times_unswept[1]-times_unswept[0])
# freqs_unswept, fft_loads_unswept = periodogram(np.transpose(loads_unswept), freq_unswept)

# mean_thrust_unswept = np.mean(loads_unswept[:, 2])
# power_unswept = -np.mean(loads_unswept[:, 5])*rot_rate
# coeff_power_unswept = power_unswept/(1/2*rho*np.pi*radius**5*rot_rate**3)
# coeff_thrust_unswept = mean_thrust_unswept/numerator_thrust

# amplitude_fx_unswept = np.max(loads_unswept[:,0])-np.min(loads_unswept[:,0])
# amplitude_fy_unswept = np.max(loads_unswept[:,1])-np.min(loads_unswept[:,1])
# amplitude_fz_unswept = np.max(loads_unswept[:,2])-np.min(loads_unswept[:,2])
# amplitude_mx_unswept = np.max(loads_unswept[:,3])-np.min(loads_unswept[:,3])
# amplitude_my_unswept = np.max(loads_unswept[:,4])-np.min(loads_unswept[:,4])
# amplitude_mz_unswept = np.max(loads_unswept[:,5])-np.min(loads_unswept[:,5])

# vibration_index_unswept = (np.sqrt((amplitude_fx_unswept)**2 + (amplitude_fy_unswept)**2 + 
#                         (amplitude_fz_unswept)**2)/mean_thrust_unswept
#             + 1/radius*np.sqrt((amplitude_mx_unswept)**2 +
#                     (amplitude_my_unswept)**2 + (amplitude_mz_unswept)**2)/mean_thrust_unswept)

# print(f"thrust coeff unswept: {coeff_thrust_unswept}")
# print(f"power coeff unswept: {coeff_power_unswept}")
# print(f"vibration index unswept: {vibration_index_unswept} \n")


# loads_no_twist,times_no_twist = af.load_extract("C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/Optimal_solution_zero_twist_same_param_thrust__post/post_dat_loads_base.dat")

# freq_no_twist = 1/(times_no_twist[1]-times_no_twist[0])
# freqs_no_twist, fft_loads_no_twist = periodogram(np.transpose(loads_no_twist), freq_no_twist)

# mean_thrust_no_twist = np.mean(loads_no_twist[:, 2])
# power_no_twist = -np.mean(loads_no_twist[:, 5])*rot_rate
# coeff_power_no_twist = power_no_twist/(1/2*rho*np.pi*radius**5*rot_rate**3)
# coeff_thrust_no_twist = mean_thrust_no_twist/numerator_thrust

# amplitude_fx_no_twist = np.max(loads_no_twist[:,0])-np.min(loads_no_twist[:,0])
# amplitude_fy_no_twist = np.max(loads_no_twist[:,1])-np.min(loads_no_twist[:,1])
# amplitude_fz_no_twist = np.max(loads_no_twist[:,2])-np.min(loads_no_twist[:,2])
# amplitude_mx_no_twist = np.max(loads_no_twist[:,3])-np.min(loads_no_twist[:,3])
# amplitude_my_no_twist = np.max(loads_no_twist[:,4])-np.min(loads_no_twist[:,4])
# amplitude_mz_no_twist = np.max(loads_no_twist[:,5])-np.min(loads_no_twist[:,5])

# vibration_index_no_twist = (np.sqrt((amplitude_fx_no_twist)**2 + (amplitude_fy_no_twist)**2 + 
#                         (amplitude_fz_no_twist)**2)/mean_thrust_no_twist
#             + 1/radius*np.sqrt((amplitude_mx_no_twist)**2 +
#                     (amplitude_my_no_twist)**2 + (amplitude_mz_no_twist)**2)/mean_thrust_no_twist)

# print(f"thrust coeff no twist: {coeff_thrust_no_twist}")
# print(f"power coeff no twist: {coeff_power_no_twist}")
# print(f"vibration index no twist: {vibration_index_no_twist}")

# loads_const_chord,times_const_chord = af.load_extract("C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/Optimal_solution_const_chord_same_param_thrust__post/post_dat_loads_base.dat")

# freq_const_chord = 1/(times_const_chord[1]-times_const_chord[0])
# freqs_const_chord, fft_loads_const_chord = periodogram(np.transpose(loads_const_chord), freq_const_chord)

# mean_thrust_const_chord = np.mean(loads_const_chord[:, 2])
# power_const_chord = -np.mean(loads_const_chord[:, 5])*rot_rate
# coeff_power_const_chord = power_const_chord/(1/2*rho*np.pi*radius**5*rot_rate**3)
# coeff_thrust_const_chord = mean_thrust_const_chord/numerator_thrust

# amplitude_fx_const_chord = np.max(loads_const_chord[:,0])-np.min(loads_const_chord[:,0])
# amplitude_fy_const_chord = np.max(loads_const_chord[:,1])-np.min(loads_const_chord[:,1])
# amplitude_fz_const_chord = np.max(loads_const_chord[:,2])-np.min(loads_const_chord[:,2])
# amplitude_mx_const_chord = np.max(loads_const_chord[:,3])-np.min(loads_const_chord[:,3])
# amplitude_my_const_chord = np.max(loads_const_chord[:,4])-np.min(loads_const_chord[:,4])
# amplitude_mz_const_chord = np.max(loads_const_chord[:,5])-np.min(loads_const_chord[:,5])

# vibration_index_const_chord = (np.sqrt((amplitude_fx_const_chord)**2 + (amplitude_fy_const_chord)**2 + 
#                         (amplitude_fz_const_chord)**2)/mean_thrust_const_chord
#             + 1/radius*np.sqrt((amplitude_mx_const_chord)**2 +
#                     (amplitude_my_const_chord)**2 + (amplitude_mz_const_chord)**2)/mean_thrust_const_chord)

# print(f"thrust coeff const chord: {coeff_thrust_const_chord}")
# print(f"power coeff const chord: {coeff_power_const_chord}")
# print(f"vibration index const chord: {vibration_index_const_chord}")


# ## Plot loads vs time and loads vs frequency

# plt.figure(2)
# plt.plot(times_opt, loads_opt[:, 0], 'r', label="optimal sol")
# plt.plot(times_unswept, loads_unswept[:, 0], 'b', label="unswept")
# plt.plot(times_const_chord, loads_const_chord[:, 0], 'g', label="const chord")
# plt.plot(times_no_twist, loads_no_twist[:, 0], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Time [s]")
# plt.ylabel("Force in X direction [N]")

# plt.figure(3)
# plt.plot(times_opt, loads_opt[:, 1], 'r', label="optimal sol")
# plt.plot(times_unswept, loads_unswept[:, 1], 'b', label="unswept")
# plt.plot(times_const_chord, loads_const_chord[:, 1], 'g', label="const chord")
# plt.plot(times_no_twist, loads_no_twist[:, 1], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Time [s]")
# plt.ylabel("Force in Y direction [N]")

# plt.figure(4)
# plt.plot(times_opt, loads_opt[:, 2], 'r', label="optimal sol")
# plt.plot(times_unswept, loads_unswept[:, 2], 'b', label="unswept")
# plt.plot(times_const_chord, loads_const_chord[:, 2], 'g', label="const chord")
# plt.plot(times_no_twist, loads_no_twist[:, 2], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Time [s]")
# plt.ylabel("Force in Z direction [N]")

# plt.figure(5)
# plt.plot(times_opt, loads_opt[:, 3], 'r', label="optimal sol")
# plt.plot(times_unswept, loads_unswept[:, 3], 'b', label="unswept")
# plt.plot(times_const_chord, loads_const_chord[:, 3], 'g', label="const chord")
# plt.plot(times_no_twist, loads_no_twist[:, 3], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Time [s]")
# plt.ylabel("Moment in X direction [N]")

# plt.figure(6)
# plt.plot(times_opt, loads_opt[:, 4], 'r', label="optimal sol")
# plt.plot(times_unswept, loads_unswept[:, 4], 'b', label="unswept")
# plt.plot(times_const_chord, loads_const_chord[:, 4], 'g', label="const chord")
# plt.plot(times_no_twist, loads_no_twist[:, 4], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Time [s]")
# plt.ylabel("Moment in Y direction [N]")

# plt.figure(7)
# plt.plot(times_opt, loads_opt[:, 5], 'r', label="optimal sol")
# plt.plot(times_unswept, loads_unswept[:, 5], 'b', label="unswept")
# plt.plot(times_const_chord, loads_const_chord[:, 5], 'g', label="const chord")
# plt.plot(times_no_twist, loads_no_twist[:, 5], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Time [s]")
# plt.ylabel("Moment in Z direction [N]")


# plt.figure(8)
# plt.plot(freqs_opt, fft_loads_opt[0, :], 'r', label="optimal sol")
# plt.plot(freqs_unswept, fft_loads_unswept[0, :], 'b', label="unswept")
# plt.plot(freqs_const_chord, fft_loads_const_chord[0, :], 'g', label="const chord")
# plt.plot(freqs_no_twist, fft_loads_no_twist[0, :], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Freq [Hz]")
# plt.ylabel("Spectral Power of force in X direction [N**2]")

# plt.figure(9)
# plt.plot(freqs_opt, fft_loads_opt[1, :], 'r', label="optimal sol")
# plt.plot(freqs_unswept, fft_loads_unswept[1, :], 'b', label="unswept")
# plt.plot(freqs_const_chord, fft_loads_const_chord[1, :], 'g', label="const chord")
# plt.plot(freqs_no_twist, fft_loads_no_twist[1, :], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Freq [Hz]")
# plt.ylabel("Spectral Power of force in Y direction [N**2]")

# plt.figure(10)
# plt.plot(freqs_opt, fft_loads_opt[2, :], 'r', label="optimal sol")
# plt.plot(freqs_unswept, fft_loads_unswept[2, :], 'b', label="unswept")
# plt.plot(freqs_const_chord, fft_loads_const_chord[2, :], 'g', label="const chord")
# plt.plot(freqs_no_twist, fft_loads_no_twist[2, :], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Freq [Hz]")
# plt.ylabel("Spectral Power of force in Z direction [N**2]")


# plt.figure(11)
# plt.plot(freqs_opt, fft_loads_opt[3, :], 'r', label="optimal sol")
# plt.plot(freqs_unswept, fft_loads_unswept[3, :], 'b', label="unswept")
# plt.plot(freqs_const_chord, fft_loads_const_chord[3, :], 'g', label="const chord")
# plt.plot(freqs_no_twist, fft_loads_no_twist[3, :], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Freq [Hz]")
# plt.ylabel("Spectral Power of moment in X direction [N**2]")

# plt.figure(12)
# plt.plot(freqs_opt, fft_loads_opt[4, :], 'r', label="optimal sol")
# plt.plot(freqs_unswept, fft_loads_unswept[4, :], 'b', label="unswept")
# plt.plot(freqs_const_chord, fft_loads_const_chord[4, :], 'g', label="const chord")
# plt.plot(freqs_no_twist, fft_loads_no_twist[4, :], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Freq [Hz]")
# plt.ylabel("Spectral Power of moment in Y direction [N**2]")

# plt.figure(13)
# plt.plot(freqs_opt, fft_loads_opt[5, :], 'r', label="optimal sol")
# plt.plot(freqs_unswept, fft_loads_unswept[5, :], 'b', label="unswept")
# plt.plot(freqs_const_chord, fft_loads_const_chord[5, :], 'g', label="const chord")
# plt.plot(freqs_no_twist, fft_loads_no_twist[5, :], 'c', label="no twist")
# plt.legend()
# plt.xlabel("Freq [Hz]")
# plt.ylabel("Spectral Power of moment in Z direction [N**2]")

# plt.show()

# radius = 2.3
# rho = 1.225
# rot_rate = 62
# numerator_thrust = (1/2*rho*np.pi*radius**4*rot_rate**2)
# numerator_power = (1/2*rho*np.pi*radius**5*rot_rate**3)

# loads,times = af.load_extract("C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/04_Worst_results/Worst_results_zero_twist_post/post_dat_loads_base.dat")

# # freq_opt = 1/(times[1]-times[0])
# # freqs_opt, fft_loads_opt = periodogram(np.transpose(loads), freq_opt)

# mean_thrust = np.mean(loads[:, 2])
# power = -np.mean(loads[:, 5])*rot_rate
# coeff_power = power/(1/2*rho*np.pi*radius**5*rot_rate**3)
# coeff_thrust = mean_thrust/numerator_thrust

# amplitude_fx = np.max(loads[:,0])-np.min(loads[:,0])
# amplitude_fy = np.max(loads[:,1])-np.min(loads[:,1])
# amplitude_fz = np.max(loads[:,2])-np.min(loads[:,2])
# amplitude_mx = np.max(loads[:,3])-np.min(loads[:,3])
# amplitude_my = np.max(loads[:,4])-np.min(loads[:,4])
# amplitude_mz = np.max(loads[:,5])-np.min(loads[:,5])

# vibration_index_opt = (np.sqrt((amplitude_fx)**2 + (amplitude_fy)**2 + 
#                         (amplitude_fz)**2)/mean_thrust
#             + 1/radius*np.sqrt((amplitude_mx)**2 +
#                     (amplitude_my)**2 + (amplitude_mz)**2)/mean_thrust)

# print(f"thrust coeff optimal: {coeff_thrust}")
# print(f"power coeff optimal: {coeff_power}")
# print(f"vibration index optimal: {vibration_index_opt}/n")