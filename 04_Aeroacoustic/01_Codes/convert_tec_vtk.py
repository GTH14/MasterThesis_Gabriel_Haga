import numpy as np
import pyvista as pv
import matplotlib.pyplot as plt

def read_tecplot_ascii(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()

    # Skip VARIABLE and ZONE headers
    data_lines = []
    for line in lines:
        if (line.strip().startswith("VARIABLES") or line.strip().startswith("ZONE") or
            line.strip().startswith("TITLE") or line.strip().startswith("TEXT")):
            continue
        data_lines.append(line)
    
    # Parse data
    data = np.loadtxt(data_lines)
    return data

def convert_to_vtk(data, output_filename='pressure.vtk'):
    # Assume columns are X, Y, Z, P
    if data.shape[1] < 4:
        raise ValueError("Expected at least 4 columns: X, Y, Z, Pressure")

    points = data[:, 0:3]
    pressure = data[:, 3]

    # Create PyVista point cloud
    cloud = pv.PolyData(points)
    cloud["Pressure"] = pressure

    # Save to VTK format
    cloud.save(output_filename)
    print(f"Saved VTK file to: {output_filename}")

if __name__ == "__main__":
    input_file = "C:/Users/hagag/TUM/MA/master_thesis_gabriel_haga/04_Aeroacoustic/case1/pressure.tec"
    output_file = "./04_Aeroacoustic/case1pressure.vtk"

    data = read_tecplot_ascii(input_file)
    plt.figure(1)
    # plt.plot(data[:,0], data[:, 3])
    plt.show()
    # convert_to_vtk(data, output_file)
