import optimization_propeller_blade.plot_functions as pfun
import matplotlib.pyplot as plt

file_path = "C:/Users/hagag/TUM/MA/11TestingAerodynamic/post_dat_loads.dat"
save_path = "C:/Users/hagag/TUM/MA/11TestingAerodynamic/Load_times_convergence.pdf"
RPM = 1250
dict_fig = pfun.plot_loads_time(file_path, save_path, RPM, angle_step_opt = True, width=13, height=8)
# fig1 = dict_fig["figs"]
# ax = dict_fig["axis"]
# fig1.show()