from paraview.simple import *
import numpy as np
import os

def run_pressure_analysis(folder, std_namefile, initial_step, step_angle, angles, inclination_angle, radial_pos, name_out_file):
    steps = list(map(int, angles / step_angle + initial_step))
    angles_list = list(map(int, angles))
    for step, current_angle in zip(steps, angles_list):
        filename = [os.path.join(folder, std_namefile+f'-{step:04d}.vtu')]
        results_pressure_vtu = XMLUnstructuredGridReader(
            registrationName='post_visual_pressure_mesh_no_wake.vtu',
            FileName=filename
        )
        results_pressure_vtu.CellArrayStatus = ['Pressure']
        results_pressure_vtu.TimeArray = 'None'

        renderView1 = GetActiveViewOrCreate('RenderView')
        Show(results_pressure_vtu, renderView1)

        renderView1.ResetCamera(False)
        renderView1.Update()

        # Convert Cell data to Point data
        cell_to_point = CellDatatoPointData(Input=results_pressure_vtu)
        cell_to_point.CellDataArraytoprocess = ['Pressure']
        Show(cell_to_point, renderView1)
        renderView1.Update()

        # Rotate based on inclination and azimuth angle
        transform = Transform(Input=cell_to_point)
        transform.Transform = 'RotateAroundOriginTransform'
        transform.Transform.Rotate = [0.0, -inclination_angle, -current_angle]
        Show(transform, renderView1)
        renderView1.Update()

        # Create a slice at the given radial position
        slice1 = Slice(Input=transform)
        slice1.SliceType = 'Plane'
        slice1.SliceType.Origin = [radial_pos, 0.0, -0.000863279914483428]
        Show(slice1, renderView1)
        renderView1.Update()

        # Plot on sorted lines and export to CSV
        plot = PlotOnSortedLines(Input=slice1)
        lineChartView1 = CreateView('XYChartView')
        display = Show(plot, lineChartView1)
        display.XArrayName = 'Points_Y'
        display.SeriesVisibility = ['Pressure (1)']

        layout1 = GetLayoutByName("Layout #1")
        AssignViewToLayout(view=lineChartView1, layout=layout1, hint=0)

        # Export CSV
        export_path = os.path.join(folder, name_out_file+"_"+f'{radial_pos:.3f}m_{current_angle:04d}deg.csv')
        ExportView(export_path, view=lineChartView1, RealNumberPrecision=12)
        Delete(lineChartView1)
        lineChartView1 = None
        print(f"Exported: {export_path}")
    # Delete(lineChartView1)
    # lineChartView1 = None
if __name__ == "__main__":
    folder = "Z:/TUM-PC/MasterThesis/Optimal_solution_no_swept_post/"
    std_namefile = "post_pressure_viz_no_wake"
    initial_step = 216
    angle_step = 5
    angles = np.array([0, 10, 20 , 30, 40, 50, 60 ,70, 80, 90, 100, 120, 130, 140, 150, 160, 170, 180])
    # angles = np.array([190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 350])
    inclination_angle = -5
    name_out = "Z:\TUM-PC\MasterThesis\pressure_dist_no_sweep_optimal_res\pressure_dist_no_sweep_optimal_res"
    radial_pos = 0.55625
    run_pressure_analysis(folder, std_namefile, initial_step, angle_step, angles, inclination_angle, radial_pos, name_out)
    
    # array([0.2    , 0.31875, 0.4375 , 0.55625, 0.675  , 0.79375, 0.9125 ,
    #    1.03125, 1.15   , 1.26875, 1.3875 , 1.50625, 1.625  , 1.74375,
    #    1.8625 , 1.98125, 2.1    ])