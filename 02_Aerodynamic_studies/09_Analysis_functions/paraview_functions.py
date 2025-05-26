from paraview.simple import *
import numpy as np
import os

def run_pressure_analysis(folder, initial_step, step_angle, inclination_angle, radial_pos,name_out_file):
    angles = np.array([0, 45, 90, 135, 180, 225, 270, 315])
    steps = list(map(int, angles / step_angle + initial_step))
    angles_list = list(map(int, angles))

    for step, current_angle in zip(steps, angles_list):
        filename = [os.path.join(folder, f'post_visual_pressure_mesh_no_wake-{step:04d}.vtu')]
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
        export_path = os.path.join(folder, name_out_file+f'{current_angle:04d}.csv')
        ExportView(export_path, view=lineChartView1, RealNumberPrecision=12)

        print(f"Exported: {export_path}")
