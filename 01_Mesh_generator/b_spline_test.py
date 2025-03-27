import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline

def plot_b_spline(control_points, num_points=100):
    # Extract x and y coordinates of control points
    control_points = np.array(control_points)
    x = control_points[:, 0]
    y = control_points[:, 1]

    # Create parameter t
    t = np.linspace(0, 1, len(control_points))
    t_new = np.linspace(0, 1, num_points)

    # Create B-spline representation
    spline = make_interp_spline(t, np.c_[x, y], k=3)  # Cubic B-spline
    spline_points = spline(t_new)

    # Plot the B-spline curve
    plt.figure(figsize=(6, 4))
    plt.plot(spline_points[:, 0], spline_points[:, 1], 'b-', label='B-spline curve')
    plt.plot(x, y, 'ro--', label='Control points')
    plt.title('2D B-spline Curve')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.grid(True)
    plt.show()

# Initial control points for y=1 line
initial_control_points = [[0, 1], [0.25, 1.5], [0.75, 1.5], [1, 1]]
plot_b_spline(initial_control_points)

# Modify control points for different curve shapes
modified_control_points = [[0, 1], [0.25, 1.5], [0.75, 0.5], [1, 1]]
plot_b_spline(modified_control_points)
