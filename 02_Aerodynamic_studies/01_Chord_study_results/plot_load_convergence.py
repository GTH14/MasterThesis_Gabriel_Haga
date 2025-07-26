import matplotlib.pyplot as plt
import numpy as np
import os

import optimization_propeller_blade.analysis_functions as afun
# plt.rcParams.update({
#     "text.usetex": True,
#     "font.family": "serif",
#     "font.size": 12
# })
main_folder = "C:/Users/hagag/TUM/MA/11TestingAerodynamic/02_Aerodynamic_studies/02_Convergence"
prefix_folder = "post_n_chord_"
vecotr_n_chord = [10,12,15,17,20,25]
plt.figure(1)
plt.title("Chord elements convergence results")
for n_chord in [10,12,15,17,20,25]:
    file_name = os.path.join(main_folder, prefix_folder+f"{n_chord}", "post_dat_loads_base.dat")
    loads, time = afun.load_extract(file_name)
    plt.plot(time, loads[:,2], label = f"Number elements = {n_chord}")
    plt.grid(True)
    plt.legend()
# main_folder = "C:/Users/hagag/TUM/MA/11TestingAerodynamic/02_Aerodynamic_studies/02_Convergence"
prefix_folder1 = "post_n_radial_"
# vecotr_n_chord = [10,12,15,17,20,22]
plt.figure(2)
plt.title("Radial elements convergence results")
for n_radius in [10,12,15,17,20,22]:
    file_name = os.path.join(main_folder, prefix_folder1+f"{n_radius}", "post_dat_loads_base.dat")
    loads, time = afun.load_extract(file_name)
    plt.plot(time, loads[:,2], label = f"Number elements = {n_radius}")
    plt.grid(True)
    plt.legend()
plt.show()