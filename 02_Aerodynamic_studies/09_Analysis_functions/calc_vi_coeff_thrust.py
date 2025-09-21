import optimization_propeller_blade.analysis_functions as afun
import numpy as np

file_path_untwist_1 =  "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/Individual0_untwisted_post/post_dat_loads_base.dat"
file_path_untwist_2 =  "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/Individual1_untwisted_post/post_dat_loads_base.dat"
file_path_untwist_3 =  "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/Individual2_untwisted_post/post_dat_loads_base.dat"

loads_untwist_1, times_untwist_1 = afun.load_extract(file_path=file_path_untwist_1, start_index=216)
loads_untwist_2, times_untwist_2 = afun.load_extract(file_path=file_path_untwist_2, start_index=216)
loads_untwist_3, times_untwist_3 = afun.load_extract(file_path=file_path_untwist_3, start_index=216)



pp_loads_1_fx = max(loads_untwist_1[:, 0]) -  min(loads_untwist_1[:, 0])
pp_loads_1_fy = max(loads_untwist_1[:, 1]) -  min(loads_untwist_1[:, 1])
pp_loads_1_fz = max(loads_untwist_1[:, 2]) -  min(loads_untwist_1[:, 2])
pp_loads_1_mx = max(loads_untwist_1[:, 3]) -  min(loads_untwist_1[:, 3])
pp_loads_1_my = max(loads_untwist_1[:, 4]) -  min(loads_untwist_1[:, 4])
pp_loads_1_mz = max(loads_untwist_1[:, 5]) -  min(loads_untwist_1[:, 5])

pp_loads_2_fx = max(loads_untwist_2[:, 0]) -  min(loads_untwist_2[:, 0])
pp_loads_2_fy = max(loads_untwist_2[:, 1]) -  min(loads_untwist_2[:, 1])
pp_loads_2_fz = max(loads_untwist_2[:, 2]) -  min(loads_untwist_2[:, 2])
pp_loads_2_mx = max(loads_untwist_2[:, 3]) -  min(loads_untwist_2[:, 3])
pp_loads_2_my = max(loads_untwist_2[:, 4]) -  min(loads_untwist_2[:, 4])
pp_loads_2_mz = max(loads_untwist_2[:, 5]) -  min(loads_untwist_2[:, 5])

pp_loads_3_fx = max(loads_untwist_3[:, 0]) -  min(loads_untwist_3[:, 0])
pp_loads_3_fy = max(loads_untwist_3[:, 1]) -  min(loads_untwist_3[:, 1])
pp_loads_3_fz = max(loads_untwist_3[:, 2]) -  min(loads_untwist_3[:, 2])
pp_loads_3_mx = max(loads_untwist_3[:, 3]) -  min(loads_untwist_3[:, 3])
pp_loads_3_my = max(loads_untwist_3[:, 4]) -  min(loads_untwist_3[:, 4])
pp_loads_3_mz = max(loads_untwist_3[:, 5]) -  min(loads_untwist_3[:, 5])

radius = 2.3
rho = 1.225
rot_rate = 62
numerator_thrust = (1/2*rho*np.pi*radius**4*rot_rate**2)
numerator_power = (1/2*rho*np.pi*radius**5*rot_rate**3)

vi_0 = 11000

vi_1 = 1/vi_0*(np.sqrt(pp_loads_1_fx**2+pp_loads_1_fy**2+pp_loads_1_fz**2)+
            1/2.3*np.sqrt(pp_loads_1_mx**2+pp_loads_1_my**2+pp_loads_1_mz**2))

vi_2 = 1/vi_0*(np.sqrt(pp_loads_2_fx**2+pp_loads_2_fy**2+pp_loads_2_fz**2)+
            1/2.3*np.sqrt(pp_loads_2_mx**2+pp_loads_2_my**2+pp_loads_2_mz**2))

vi_3 = 1/vi_0*(np.sqrt(pp_loads_3_fx**2+pp_loads_3_fy**2+pp_loads_3_fz**2)+
            1/2.3*np.sqrt(pp_loads_3_mx**2+pp_loads_3_my**2+pp_loads_3_mz**2))

ct_1 = np.mean(loads_untwist_1[:, 2])/numerator_thrust
ct_2 = np.mean(loads_untwist_2[:, 2])/numerator_thrust
ct_3 = np.mean(loads_untwist_3[:, 2])/numerator_thrust
print(f"Point 1: {vi_1}, {ct_1}")
print(f"forces: {pp_loads_1_fx}, {pp_loads_1_fy}, {pp_loads_1_fz}")
print(f"forces: {pp_loads_1_mx}, {pp_loads_1_my}, {pp_loads_1_mz}\n")
print(f"Point 2: {vi_2}, {ct_2}")
print(f"forces: {pp_loads_2_fx}, {pp_loads_2_fy}, {pp_loads_2_fz}")
print(f"forces: {pp_loads_2_mx}, {pp_loads_2_my}, {pp_loads_2_mz}\n")
print(f"Point 3: {vi_3}, {ct_3}")
print(f"forces: {pp_loads_3_fx}, {pp_loads_3_fy}, {pp_loads_3_fz}")
print(f"forces: {pp_loads_3_mx}, {pp_loads_3_my}, {pp_loads_3_mz}\n")
