import optimization_propeller_blade.analysis_functions as afun
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import periodogram

filepath = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/00_Optimal_no_anhedral/Optimal_solution_rectangular_thrust__post/post_dat_loads_base.dat"
loads, time = afun.load_extract(file_path=filepath)

print(time)
freq1 = 1/(time[1]-time[0])
freq = 1/(np.mean(np.diff(np.transpose(time))))
print(freq1)
print(freq)
freqs_fx, ffd_fx = periodogram(loads[:, 0], freq1)
freqs_fy, ffd_fy = periodogram(loads[:, 1], freq1)
freqs_fz, ffd_fz = periodogram(loads[:, 2], freq1)
freqs_mx, ffd_mx = periodogram(loads[:, 3], freq1)
freqs_my, ffd_my = periodogram(loads[:, 4], freq1)
freqs_mz, ffd_mz = periodogram(loads[:, 5], freq1)

plt.figure(1)
plt.plot(freqs_fx, ffd_fx, label = "Fx")
plt.plot(freqs_fy, ffd_fy, label = "Fy")
plt.plot(freqs_fz, ffd_fz, label = "Fz")
plt.plot(freqs_mx, ffd_mx, label = "Mx")
plt.plot(freqs_my, ffd_my, label = "My")
plt.plot(freqs_mz, ffd_mz, label = "Mz")

plt.legend()
plt.grid(True)
plt.show()