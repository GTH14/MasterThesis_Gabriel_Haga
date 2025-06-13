import numpy as np
import matplotlib.pyplot as plt

from optimization_propeller_blade import mesh_functions as mfun

weights_chord =  [0.4, 0.21142603, 0.69409892, 0.68200418, 0.05]
weights_twist = [0.21453735, 0.11353276, 0.26343332, 0.08492114]
weights_anhedral = [0., 0., 0., 0., 0.]
weights_sweep = [ 0., 0.07298361, 0.26715559, 0.39674654, -0.09954739]

num_rad_points = 100
rad_points = np.linspace(0, 1, num_rad_points)

chord_dist = mfun.create_curve_bspline(weights_chord, num_rad_points)
twist_dist = mfun.create_curve_bspline(weights_twist, num_rad_points)
anhedral_dist = mfun.create_curve_bspline(weights_anhedral, num_rad_points)
sweep_dist = mfun.create_curve_bspline(weights_sweep, num_rad_points)

print(chord_dist)
plt.figure(1)
plt.plot(rad_points, chord_dist)
plt.title("Chord distribution")
plt.figure(2)
plt.plot(rad_points, twist_dist)
plt.title("Twist distribution")
plt.figure(3)
plt.plot(rad_points, anhedral_dist)
plt.title("Anhedral distribution")
plt.figure(4)
plt.plot(rad_points, sweep_dist)
plt.title("Sweep distribution")

plt.show()