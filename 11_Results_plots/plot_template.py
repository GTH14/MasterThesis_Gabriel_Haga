    import numpy as np
import matplotlib.pyplot as plt
import argparse

# Parse command-line arguments for window size
parser = argparse.ArgumentParser(description="Plot a graph with LaTeX-formatted titles and labels.")
parser.add_argument("--width", type=int, default=8, help="Width of the plot window (in inches)")
parser.add_argument("--height", type=int, default=6, help="Height of the plot window (in inches)")
parser.add_argument("--figwidth", type=int, default=800, help="Width of the figure window (in pixels)")
parser.add_argument("--figheight", type=int, default=600, help="Height of the figure window (in pixels)")
args = parser.parse_args()

# Enable LaTeX formatting in plots
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 14
})

# Generate example data
x = np.linspace(0, 2 * np.pi, 100)
y = np.sin(x)

# Create the plot with specified window size
fig, ax = plt.subplots(figsize=(args.width, args.height))
fig.canvas.manager.window.wm_geometry(f"{args.figwidth}x{args.figheight}")
ax.plot(x, y, label=r"$y = \sin(x)$", color='blue')

# Add LaTeX formatted title and axis labels
ax.set_title(r"\textbf{Plot of} $y = \sin(x)$ ")
ax.set_xlabel(r"$x$ (radians)")
ax.set_ylabel(r"$y$ (amplitude)")

# Add a legend
ax.legend()

# Show grid
ax.grid(True)

# Show the plot
plt.show()