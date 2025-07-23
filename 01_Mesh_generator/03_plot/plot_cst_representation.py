import optimization_propeller_blade.mesh_functions as mfun
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 12
})

span_dist = np.linspace(0, 1, 100)
weights =  [0.4, 0.59318449, 0.5803616, 0.69555815, 0.05]
curve = mfun.cst_spanwise_dist(weights, span_dist, 0, 0)

# curve_points = np.array(curve_obj.evalpts)
# control_points = np.array(curve_obj.ctrlpts)
# knots = np.array(curve_obj.knotvector)
# knots_points = np.interp(knots, curve_points[:, 0], curve_points[:,1])


# print(knots_points)
fig, ax = plt.subplots(figsize=(8,6))
ax.plot(span_dist, curve, label = "CST curve")
ax.scatter([0, 0.25, 0.5, 0.75, 1], weights, label = "Weights", color = "darkorange")
# ax.scatter(knots, knots_points)
ax.set_xlabel(r"Radial position $r/R [-]$")
ax.set_ylabel(r"Curve value [-]")
ax.set_title(r"\textbf{Illustration of the B-Spline implementation}")
ax.grid(True)
ax.legend(loc="lower left")
fig.savefig("C:/Users/hagag/TUM/MA/00MeshGenerator/Images/cst_implementatio.pdf", backend = 'pgf')
plt.show()