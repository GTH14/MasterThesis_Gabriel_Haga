import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load the image in grayscale
image_path = "/home/HT/ge92sos/Pictures/Screenshot from 2025-03-20 17-50-01.png"  # Change this to your actual file path
image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

# Apply edge detection
edges = cv2.Canny(image, 50, 150)

## Display the detected edges
#plt.imshow(edges, cmap="gray")
#plt.title("Detected Edges")
#plt.show()

# Find contours
contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

# Visualize the contours
contour_img = np.zeros_like(image)
cv2.drawContours(contour_img, contours, -1, (255), 1)
#
#plt.imshow(contour_img, cmap="gray")
#plt.title("Extracted Contours")
#plt.show()

# Get image dimensions
height, width = image.shape

# Define the real-world axis limits based on the plot
x_min, x_max = 0, 360  # Rotor Azimuth in degrees
y_min, y_max = -0.8, 0.0  # C_P range

# Convert pixel positions to real data
data_points = []

for contour in contours:
    for point in contour:
        px, py = point[0]  # Extract x, y pixel coordinates

        # Map pixel positions to graph data values
        x_value = x_min + (px / width) * (x_max - x_min)
        y_value = y_max - (py / height) * (y_max - y_min)

        data_points.append((x_value, y_value))

# Convert to NumPy array
data_points = np.array(data_points)

# Plot the extracted data
plt.scatter(data_points[:, 0], data_points[:, 1], s=1, color='red')
plt.xlabel("ROTOR AZIMUTH (degrees)")
plt.ylabel(r"$C_P$")
plt.title("Extracted Data Points")
plt.grid(True)
plt.show()
