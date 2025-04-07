from geomdl import BSpline
import numpy as np
from matplotlib import pyplot as plt
# Create a 3-dimensional B-spline Curve
curve = BSpline.Curve()

# Set degree
curve.degree = 2

# Set control points
curve.ctrlpts = [[0,0], [1, 1], [1.5, 2], [2, 1],[3, 0]]

# Set knot vector
curve.knotvector = [0,0, 0, 1, 2, 3, 3, 3]

# Set evaluation delta (controls the number of curve points)
curve.delta = 0.01

# Get curve points (the curve will be automatically evaluated)
curve_points = np.array(curve.evalpts)

plt.plot(curve_points[:,0],curve_points[:,1])