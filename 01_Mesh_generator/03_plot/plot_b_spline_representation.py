import optimization_propeller_blade.mesh_functions as mfun
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 12
})

ctrl_points =  [0.4, 0.59318449, 0.5803616, 0.69555815, 0.05]
no_use, curve_obj = mfun.create_curve_bspline(ctrl_points, 100)

curve_points = np.array(curve_obj.evalpts)
control_points = np.array(curve_obj.ctrlpts)
knots = np.array(curve_obj.knotvector)
knots_points = np.interp(knots, curve_points[:, 0], curve_points[:,1])


# print(knots_points)
fig, ax = plt.subplots(figsize=(8,6))
ax.plot(curve_points[:, 0], curve_points[:, 1], label = r"B-Spline curve")
ax.scatter(control_points[:, 0], control_points[:, 1], color = "darkorange", label = r"Control points")
ax.scatter(knots, knots_points, label = r"Knots", color = "seagreen", marker="x")
ax.set_xlabel(r"Radial position $r/R [-]$")
ax.set_ylabel(r"Curve value [-]")
ax.set_title(r"\textbf{Illustration of the B-Spline implementation}")
ax.grid(True)
ax.legend(loc="lower left")
fig.savefig("C:/Users/hagag/TUM/MA/00MeshGenerator/Images/bspline.pdf", backend = 'pgf')
plt.show()