import numpy as np
import matplotlib.pyplot as plt
from optimization_propeller_blade import analysis_functions as af
# angles = np.array([0, 10, 20 , 30, 40, 50, 60 ,70, 80, 90, 100, 110, 120,
#                     130, 140, 150, 160, 170, 180, 190, 200, 210, 220,
#                     230, 240, 250, 260, 270, 280, 290, 300, 310, 320,
#                     330, 340, 350])
# radial_positions =np.array([0.2    , 0.31875, 0.4375 , 0.55625, 0.675  , 0.79375, 0.9125 ,
#     1.03125, 1.15   , 1.26875, 1.3875 , 1.50625, 1.625  , 1.74375,
#     1.8625 , 1.98125, 2.1    ])

# lift_dist = np.zeros((len(angles), len(radial_positions)))

# # base_file_name = "/home/HT/ge92sos/Results/03_Optimization/2025-05-09__14_44_49_analysis_results/pressure_dists/pressure_dist_"
# base_file_name = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/Pressure_dists_no_swept/pressure_dist_no_swept_"



# for index_rad, radial_pos in enumerate(radial_positions):
#     for index_angle, angle in enumerate(angles):
#         file_name = base_file_name + f"{radial_pos:0.3f}m_{angle:04d}deg.csv"
        
#         lift_dist[index_angle, index_rad] = af.calculate_sec_loads(file_name)
#         if abs(lift_dist[index_angle, index_rad]) > 100000:
#             lift_dist[index_angle, index_rad] = 0
        
# radial_pos_mesh, angles_mesh = np.meshgrid(radial_positions, angles)

# #    fig = plt.figure(figsize = (12,4))
# #    
# #    ax = fig.add_subplot(121, projection='polar')
# #    
# fig, ax = plt.subplots(subplot_kw=dict(projection='polar'))
# # ax.scatter(radial_pos_mesh, angles_mesh, lift_dist)


# x = radial_pos_mesh*np.cos(np.radians(angles_mesh))
# y = radial_pos_mesh*np.sin(np.radians(angles_mesh))
# cax = ax.contourf(np.radians(angles_mesh), radial_pos_mesh, lift_dist, cmap = 'jet',vmin=-2009, vmax=14000)
# cbar = fig.colorbar(cax, ax=ax)
# fig.show()
# fig.savefig("C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/Optimal_solution_no_swept_post/polar_plot_sec_lift_limited_2.png")

radius = 2.3
rho = 1.225
rot_rate = 62
numerator_thrust = (1/2*rho*np.pi*radius**4*rot_rate**2)
numerator_power = (1/2*rho*np.pi*radius**5*rot_rate**3)

loads,times = af.load_extract("Z:/TUM-PC/MasterThesis/03_Optimization_results/00_Optimal_results_no_anhedral/Optimal_solution_no_swept_thrust_post/post_dat_loads_base.dat")
mean_thrust = np.mean(loads[:, 2])
power = -np.mean(loads[:, 5])*rot_rate
coeff_power = power/(1/2*rho*np.pi*radius**5*rot_rate**3)
coeff_thrust = mean_thrust/numerator_thrust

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
numerator_thrust = 206990.6311579562