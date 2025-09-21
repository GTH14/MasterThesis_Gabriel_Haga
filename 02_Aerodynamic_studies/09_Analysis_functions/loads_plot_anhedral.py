import numpy as np
import matplotlib.pyplot as plt
import optimization_propeller_blade.analysis_functions as afun

file_path_opt = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/00_Max_thrust_Min_vibe_post/post_dat_loads_base.dat"
file_path_chord = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/01_Optimal_solution_const_chord_thrust_post/post_dat_loads_base.dat"
file_path_twist = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/03_Optimal_solution_untwisted_thrust__post/post_dat_loads_base.dat"
file_path_sweep = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/02_Optimal_solution_unswept_thrust_post/post_dat_loads_base.dat"
file_path_anhedral = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/04_Optimal_solution_zero_anhedral_thrust__post/post_dat_loads_base.dat"
file_path_const_anhedral = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/02_Optimal_anhedral_lim/05_Redone_chord_const_zero_anhedral_full_post/post_dat_loads_base.dat"


loads_opt, times_opt = afun.load_extract(file_path=file_path_opt, start_index=216)
loads_chord, times_chord = afun.load_extract(file_path=file_path_chord, start_index=216)
loads_twist, times_twist = afun.load_extract(file_path=file_path_twist, start_index=216)
loads_sweep, times_sweep = afun.load_extract(file_path=file_path_sweep, start_index=216)
loads_anhedral, times_anhedral = afun.load_extract(file_path=file_path_anhedral, start_index=216)
loads_const_anhedral, times_const_anhedral = afun.load_extract(file_path=file_path_const_anhedral, start_index=216)

azimuth_opt = 180/np.pi*62*(times_opt - times_opt[0])
azimuth_chord = 180/np.pi*62*(times_chord - times_chord[0])
azimuth_twist = 180/np.pi*62*(times_twist - times_twist[0])
azimuth_sweep = 180/np.pi*62*(times_sweep - times_sweep[0])
azimuth_anhedral = 180/np.pi*62*(times_anhedral - times_sweep[0])
azimuth_const_anhedral = 180/np.pi*62*(times_sweep - times_sweep[0])



load_names = ["Fx", "Fy", "Fz", "Mx", "My", "Mz"]
for i in range(len(loads_chord[0, :])):
    plt.figure(i)
    plt.plot(azimuth_opt , loads_opt[:, i] , label = f"optimal: {load_names[i]}")
    plt.plot(azimuth_chord , loads_chord[:, i] , label = f"constant chord: {load_names[i]}", linestyle="--")
    plt.plot(azimuth_twist , loads_twist[:, i] , label = f"untwisted: {load_names[i]}", linestyle="-.")
    plt.plot(azimuth_sweep , loads_sweep[:, i] , label = f"unswept: {load_names[i]}",linestyle=":")
    plt.plot(azimuth_anhedral , loads_anhedral[:, i] , label = f"zero anhedral: {load_names[i]}",linestyle=":")
    plt.plot(azimuth_sweep , loads_const_anhedral[:, i] , label = f"constant chord + zero anhedral; {load_names[i]}",linestyle=":")
    
    plt.legend()
    plt.grid(True)
    print(f"optimal amplitude {load_names[i]}: {max(loads_opt[:, i]) -  min(loads_opt[:, i])}")
    print(f"chord amplitude {load_names[i]}: {max(loads_chord[:, i]) -  min(loads_chord[:, i])}")
    print(f"twist amplitude {load_names[i]}: {max(loads_twist[:, i]) -  min(loads_twist[:, i])}")
    print(f"sweep amplitude {load_names[i]}: {max(loads_sweep[:, i]) -  min(loads_sweep[:, i])}")
    print(f"anhedral amplitude {load_names[i]}: {max(loads_anhedral[:, i]) -  min(loads_anhedral[:, i])}")
    print(f"constant chord + zero anhedral amplitude {load_names[i]}: {max(loads_const_anhedral[:, i]) -  min(loads_const_anhedral[:, i])} \n")

    # if i>2:
    #     print(f"optimal amplitude {load_names[i]}: {max(loads_opt[:, i]) -  min(loads_opt[:, i])}")
    #     print(f"chord amplitude {load_names[i]}: {(max(loads_chord[:, i]) -  min(loads_chord[:, i]))/2.3}")
    #     print(f"twist amplitude {load_names[i]}: {(max(loads_twist[:, i]) -  min(loads_twist[:, i]))/2.3}")
    #     print(f"sweep amplitude {load_names[i]}: {(max(loads_sweep[:, i]) -  min(loads_sweep[:, i]))/2.3} \n")
print(np.mean(loads_opt[:, 2]))
print(np.mean(loads_chord[:, 2]))
print(np.mean(loads_twist[:, 2]))
print(np.mean(loads_sweep[:, 2]))
print(np.mean(loads_anhedral[:, 2]))
print(np.mean(loads_const_anhedral[:, 2]))
plt.show()

# forces_contribution_opt= (888.4399405176459**2+812.622858528273**2+2302.75913772047**2)**(1/2)
# moment_contribution_opt=(14227.561754990127**2+13362.45507373657**2+929.3548075271019**2)**(1/2)

# print(forces_contribution_opt)
# print(moment_contribution_opt)