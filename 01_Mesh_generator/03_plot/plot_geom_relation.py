import numpy as np
import matplotlib.pyplot as plt
from scipy.special import comb
from matplotlib.patches import Arc
# -------------------------
# Define the CST Function
# -------------------------

def class_shape(w, x, N1, N2, dz):
# =============================================================================
# 
#     Compute the Class-Shape Function (CSF) y-coordinates.
# 
#     Parameters:
#     w : list or numpy array
#         CST weights for the shape function
#     x : numpy array
#         x-coordinates
#     N1 : float
#         Parameter for the Class function
#     N2 : float
#         Parameter for the Class function
#     dz : float
#         Trailing edge thickness
# 
#     Returns:
#     y : numpy array
#         y-coordinates computed using CST method
# 
# =============================================================================
    # Class function
    C = (x ** N1) * ((1 - x) ** N2)

    # Shape function using Bernstein Polynomials
    n = len(w) - 1  # Order of Bernstein polynomials

    # Compute Bernstein Polynomial Coefficients
    K = comb(n, np.arange(n + 1))

    # Shape function values
    S = np.zeros_like(x)
    for i in range(len(x)):
        for j in range(n + 1):
            S[i] += w[j] * K[j] * (x[i] ** j) * ((1 - x[i]) ** (n - j))

    # Compute final y output
    y = C * S + x * dz

    return y

def compute_derivatives(x, z):
    dz_dx = np.gradient(z, x)
    d2z_dx2 = np.gradient(dz_dx, x)
    return dz_dx, d2z_dx2

def radius_of_curvature(x, z):
    dz_dx, d2z_dx2 = compute_derivatives(x, z)
    # Leading edge is at x = 0
    R = ((1 + dz_dx[0]**2)**1.5) / np.abs(d2z_dx2[0])
    return R
from matplotlib.patches import Arc

def draw_trailing_edge_angle(ax, x_te, z_te, beta_rad):
    arc_radius = 0.045

    # Convert to degrees and ensure correct direction
    beta_deg = np.degrees(beta_rad)

    # Start angle: horizontal axis (0°), end angle: direction of surface
    if beta_deg < 0:
        theta1 = 0
        theta2 = beta_deg  # negative = downward
    else:
        theta1 = 0
        theta2 = beta_deg

    # Arc always goes CCW from theta1 to theta2.
    # If beta_deg < 0, wrap from 0 to 360 + beta_deg (e.g., -10° -> 350°)
    if beta_deg < 0:
        theta2 = 360 + beta_deg

    arc = Arc((x_te, z_te), 2 * arc_radius, 2 * arc_radius,
              angle=0, theta1=theta1, theta2=theta2,
              color='green', linewidth=1)

    ax.add_patch(arc)

    # Label slightly offset below the arc
    label_x = x_te - 0.055
    label_z = z_te - 0.035
    ax.text(label_x, label_z, r'$\beta$', fontsize=12, color='green')

# Add to plot
# -------------------------
# Set Up Grid
# -------------------------

x = np.linspace(0, 1, 300)
z = class_shape([1, 1, 1, 1, 1],x, 0.5, 1, 0)

# Compute trailing edge slope for β angle
slope_TE = (z[-1] - z[-10]) / (x[-1] - x[-10])  # Approximate last segment
beta_rad = np.arctan(slope_TE)
beta_deg = np.degrees(beta_rad)

R_le = 1/2
zeta = np.linspace(0, np.pi, 100)
x_circle = R_le*(np.cos(zeta)+1)
y_circle = R_le*np.sin(zeta)
# -------------------------
# Plotting
# -------------------------
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 12
})

fig, ax = plt.subplots(figsize = (8,4))
ax.plot(x, z, 'r', label="CST Curve")

# Draw grid

# ax.grid(True, which='both', color='green', linestyle='-', linewidth=0.5)

# Z_max line
# z_max = np.max(z)
# ax.hlines(z_max, 0.1, 0.9, colors='b', linestyles='dotted', linewidth=2)
# ax.text(0.91, z_max, r'$Z_{MAX}$', va='center', fontsize=12)

# Beta line (tangent at trailing edge)
x_te = x[-1]
z_te = z[-1]
line_len = 0.2
x_beta = [x_te, x_te - line_len]
z_beta = [z_te, z_te - line_len * slope_TE]
ax.plot(x_beta, z_beta, 'g--', linewidth=2)
ax.text(x_te - 0.12, z_te + 0.03, r'$\beta$', fontsize=12, color = 'g')

# # Delta Z/C
# ax.plot([x_te, x_te], [0, z_te], 'k--')
# ax.text(x_te + 0.01, z_te / 2, r'$\Delta Z / C$', fontsize=12)

# Circunference LE
ax.plot(x_circle, y_circle, 'k--')
ax.plot([0,R_le], [0, 0], 'b' )
ax.text(R_le/2, 0+0.02, r'$R_{LE}$', fontsize=12, color= 'b')
ax.set_xticks(np.linspace(0, 1, 11))
ax.set_yticks(np.linspace(0, 0.5, 11))
ax.set_aspect('equal')
ax.grid(True)

beta_rad = np.arctan(slope_TE)
print(beta_rad)
ang_arc_beta = np.linspace(np.pi, np.pi-beta_rad, 100)
x_arc = 1+0.05*(np.cos(ang_arc_beta))
y_arc = -0.05*np.sin(ang_arc_beta)
print(y_arc)
ax.plot(x_arc, y_arc, 'g')

# beta_deg = np.degrees(beta_rad)


# draw_trailing_edge_angle(ax, x_te, z_te, beta_deg)
# S(x/L)l
# ax.text(0.4, z[int(len(z) * 0.4)] + 0.01, r'$S(x/L)$', fontsize=12)
# Add to main plot
# Labels
ax.set_xlabel(r'$x/c$')
ax.set_ylabel(r'$z/c$')
ax.set_title(r'CST Curve and Geometric Markings')
ax.set_aspect('auto')
fig.savefig('C:/Users/hagag/TUM/MA/00MeshGenerator/Images/geometry_relation.pdf', backend = 'pgf')

plt.tight_layout()
plt.show()
