import optimization_propeller_blade.analysis_functions as afun
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import periodogram

filepath = "/mnt/c/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/Chord_radial_num_post/post_dat_loads_base.dat"
loads, time = afun.load_extract(file_path=filepath)

# print(time)
freq1 = 1/(time[1]-time[0])
freq = 1/(np.mean(np.diff(np.transpose(time))))
# print(freq1)
# print(freq)
freqs_fx, ffd_fx = periodogram(loads[:, 0], freq1)
freqs_fy, ffd_fy = periodogram(loads[:, 1], freq1)
freqs_fz, ffd_fz = periodogram(loads[:, 2], freq1)
freqs_mx, ffd_mx = periodogram(loads[:, 3], freq1)
freqs_my, ffd_my = periodogram(loads[:, 4], freq1)
freqs_mz, ffd_mz = periodogram(loads[:, 5], freq1)

plt.figure(1)
plt.plot(time, loads[:, 0], label = "Fx")
plt.plot(time, loads[:, 1], label = "Fy")
plt.plot(time, loads[:, 2], label = "Fz")
plt.figure(2)
plt.plot(time, loads[:, 3], label = "Mx")
plt.plot(time, loads[:, 4], label = "My")
plt.plot(time, loads[:, 5], label = "Mz")

# plt.legend()
plt.grid(True)

plt.figure(3)
plt.plot(freqs_fx, ffd_fx, label = "Fx")
plt.plot(freqs_fy, ffd_fy, label = "Fy")
plt.plot(freqs_fz, ffd_fz, label = "Fz")
plt.figure(4)
plt.plot(freqs_mx, ffd_mx, label = "Mx")
plt.plot(freqs_my, ffd_my, label = "My")
plt.plot(freqs_mz, ffd_mz, label = "Mz")

# plt.legend()
plt.grid(True)
# plt.show()
filepath1 = "/mnt/c/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/Chord_radial_num_post/post_dat_loads_base.dat"
loads1, time1 = afun.load_extract(file_path=filepath1)

# print(time1)
freq1 = 1/(time1[1]-time1[0])
freq = 1/(np.mean(np.diff(np.transpose(time))))
# print(freq1)
# print(freq)
freqs_fx1, ffd_fx1 = periodogram(loads1[:, 0], freq1)
freqs_fy1, ffd_fy1 = periodogram(loads1[:, 1], freq1)
freqs_fz1, ffd_fz1 = periodogram(loads1[:, 2], freq1)
freqs_mx1, ffd_mx1 = periodogram(loads1[:, 3], freq1)
freqs_my1, ffd_my1 = periodogram(loads1[:, 4], freq1)
freqs_mz1, ffd_mz1 = periodogram(loads1[:, 5], freq1)

plt.figure(1)
plt.scatter(time, loads1[:, 0], label = "Fx_opt", marker="o")
plt.scatter(time, loads1[:, 1], label = "Fy_opt", marker="o")
plt.scatter(time, loads1[:, 2], label = "Fz_opt", marker="o")
plt.legend()
plt.grid(True)

plt.figure(2)
plt.scatter(time, loads1[:, 3], label = "Mx_opt", marker="o")
plt.scatter(time, loads1[:, 4], label = "My_opt", marker="o")
plt.scatter(time, loads1[:, 5], label = "Mz_opt", marker="o")
plt.legend()
plt.grid(True)

plt.figure(3)
plt.scatter(freqs_fx1, ffd_fx1, label = "Fx_opt", marker="o")
plt.scatter(freqs_fy1, ffd_fy1, label = "Fy_opt", marker="o")
plt.scatter(freqs_fz1, ffd_fz1, label = "Fz_opt", marker="o")
plt.legend()
plt.grid(True)

plt.figure(4)
plt.scatter(freqs_mx1, ffd_mx1, label = "Mx_opt", marker="o")
plt.scatter(freqs_my1, ffd_my1, label = "My_opt", marker="o")
plt.scatter(freqs_mz1, ffd_mz1, label = "Mz_opt", marker="o")
plt.legend()
plt.grid(True)
plt.show()