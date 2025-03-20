import numpy as np
import matplotlib.pyplot as plt

# Define x-axis values (Rotor Azimuth, in degrees)
azimuth = np.linspace(0, 360, 200)

# Define x/c locations and corresponding CP baselines
xc_values = [0.86, 0.55, 0.32, 0.24, 0.18, 0.15, 0.12, 0.09, 0.06, 0.03]
zero_levels = np.linspace(0, -0.8, len(xc_values))  # Define where each zero line should be

# Create the plot
fig, ax = plt.subplots(figsize=(8, 6))

# Plot each curve with a unique zero reference at the y-axis
for i, (xc, zero) in enumerate(zip(xc_values, zero_levels)):
    cp_variation = 0.2 * np.sin(np.radians(azimuth))  # Simulated CP function
    cp_curve = zero + cp_variation  # Offset curve so zero starts at different y locations
    ax.plot(azimuth, cp_curve, 'k')  # Black lines like the reference plot
    
    # Mark the zero line for each curve
    ax.hlines(zero, xmin=0, xmax=360, colors='gray', linestyles='dotted', linewidth=0.8)

    # Label the x/c values at the top
    ax.text(370, zero, f"{xc:.2f}", verticalalignment="center")

# Labels and title
ax.set_xlabel("ROTOR AZIMUTH, deg")
ax.set_ylabel(r"$C_P$")
ax.set_title(r"$C_P$ vs. Rotor Azimuth for different $x/c$ values")

# Adjust axes limits
ax.set_xlim(0, 400)  # Extend x-axis slightly for labels
ax.set_ylim(-0.9, 0.1)

# Show grid (optional)
ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.7)

# Show the plot
plt.show()
