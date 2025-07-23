import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 12
})
# B-spline degree
p = 3

# Initial control points (clearly spaced)
control_points = np.array([
    [0.0, 0.0],
    [2.0, 2.0],
    [4.0, 0.0],  # <-- we'll move this one
    [6.0, -1.0],
    [8.0, 0.0],
    [10.0, 1.0],
    [12.0, 0.0]
])

# Create a modified version with one control point lifted
control_points_mod = control_points.copy()
control_points_mod[2][1] += 3.0  # raise 3rd point (local effect only)

# Number of control points
n = len(control_points) - 1

# Create a clamped uniform knot vector
m = n + p + 1
knot_vector = np.concatenate((
    np.zeros(p),
    np.linspace(0, 1, m - 2 * p + 1),
    np.ones(p)
))

# De Boor's algorithm
def de_boor(u, k, t, c, p):
    d = [c[j + k - p].copy() for j in range(p + 1)]
    for r in range(1, p + 1):
        for j in range(p, r - 1, -1):
            i = j + k - p
            denom = t[i + p - r + 1] - t[i]
            alpha = (u - t[i]) / denom if denom != 0 else 0
            d[j] = (1.0 - alpha) * d[j - 1] + alpha * d[j]
    return d[p]

# Evaluate B-spline
def evaluate_b_spline(ctrl_pts, knot_vec, degree, resolution=200):
    u_vals = np.linspace(0, 1, resolution)
    curve = []
    for u in u_vals:
        for k in range(len(knot_vec) - 1):
            if knot_vec[k] <= u < knot_vec[k + 1]:
                break
        else:
            k = len(knot_vec) - degree - 2
        curve.append(de_boor(u, k, knot_vec, ctrl_pts, degree))
    return np.array(curve)

# Evaluate both curves
curve_orig = evaluate_b_spline(control_points, knot_vector, p)
curve_mod = evaluate_b_spline(control_points_mod, knot_vector, p)

# print(len(knot_vector))
# Plotting
fig, axs = plt.subplots(1, 2, figsize=(14, 5))

# Plot original
axs[0].plot(curve_orig[:, 0], curve_orig[:, 1], label=r'Original B-spline', color='blue')
axs[0].plot(control_points[:, 0], control_points[:, 1], '--o', color='red', label=r'Control Points')
axs[0].scatter(12*knot_vector, np.interp(12*knot_vector, curve_orig[:, 0], curve_orig[:, 1]), 
               color='k', s=30, label='Knots')
axs[0].set_title(r'Original Curve')
axs[0].set_xlabel(r'$x$')
axs[0].set_ylabel(r'$y$')
axs[0].legend()
axs[0].axis('equal')
axs[0].grid(True)

# Plot modified
axs[1].plot(curve_mod[:, 0], curve_mod[:, 1], label=r'Modified B-spline', color='green')
axs[1].plot(control_points_mod[:, 0], control_points_mod[:, 1], '--o', color='red', label=r'Control Points')
axs[1].scatter(12*knot_vector, np.interp(12*knot_vector, curve_mod[:, 0], curve_mod[:, 1]), 
               color='k', s=30, label='Knots')
axs[1].set_title(r'Modified Curve (One Control Point Moved)')
axs[1].set_xlabel(r'$x$')
axs[1].set_ylabel(r'$y$')
axs[1].legend()
axs[1].axis('equal')
axs[1].grid(True)

fig.savefig("C:/Users/hagag/TUM/MA/00MeshGenerator/Images/bspline_point_moving.pdf", backend='pgf')
plt.tight_layout()
plt.show()
