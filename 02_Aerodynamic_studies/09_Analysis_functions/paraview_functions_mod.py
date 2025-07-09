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
        cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1', Input=results_pressure_vtu)

        # get active view
        renderView1 = GetActiveViewOrCreate('RenderView')

        # show data in view
        cellDatatoPointData1Display = Show(cellDatatoPointData1, renderView1, 'UnstructuredGridRepresentation')

        # trace defaults for the display properties.
        cellDatatoPointData1Display.Representation = 'Surface'

        # hide data in view
        Hide(results_pressure_vtu, renderView1)

        # update the view to ensure updated data information
        renderView1.Update()

        # create a new 'Transform'
        transform1 = Transform(registrationName='Transform1', Input=cellDatatoPointData1)
        ShowInteractiveWidgets(proxy=transform1.Transform)
        transform1.Transform = 'RotateAroundOriginTransform'
        transform1.Transform.Rotate = [0.0, -inclination_angle, -current_angle]
        transform1Display = Show(transform1, renderView1, 'UnstructuredGridRepresentation')
        transform1Display.Representation = 'Surface'
        Hide(cellDatatoPointData1, renderView1)
        renderView1.Update()

        # create a new 'Slice'
        slice1 = Slice(registrationName='Slice1', Input=transform1)
        slice1.SliceType.Origin = [0.0, 0.0, 0]
        slice1Display = Show(slice1, renderView1, 'GeometryRepresentation')
        slice1Display.Representation = 'Surface'
        Hide(transform1, renderView1)
        renderView1.Update()
        slice1.SliceType.Origin = [radial_pos, 0.0, 0]

        # update the view to ensure updated data information
        renderView1.Update()

        # create a new 'Plot On Sorted Lines'
        plotOnSortedLines1 = PlotOnSortedLines(registrationName='PlotOnSortedLines1', Input=slice1)
        lineChartView1 = CreateView('XYChartView')
        plotOnSortedLines1Display = Show(plotOnSortedLines1, lineChartView1, 'XYChartRepresentation')

        layout1 = GetLayoutByName("Layout #1")

        # add view to a layout so it's visible in UI
        AssignViewToLayout(view=lineChartView1, layout=layout1, hint=0)

        # Properties modified on plotOnSortedLines1Display
        plotOnSortedLines1Display.SeriesOpacity = ['arc_length (segment_0)', '1', 'Pressure (segment_0)', '1', 'Points_X (segment_0)', '1', 'Points_Y (segment_0)', '1', 'Points_Z (segment_0)', '1', 'Points_Magnitude (segment_0)', '1']
        plotOnSortedLines1Display.SeriesPlotCorner = ['Points_Magnitude (segment_0)', '0', 'Points_X (segment_0)', '0', 'Points_Y (segment_0)', '0', 'Points_Z (segment_0)', '0', 'Pressure (segment_0)', '0', 'arc_length (segment_0)', '0']
        plotOnSortedLines1Display.SeriesLineStyle = ['Points_Magnitude (segment_0)', '1', 'Points_X (segment_0)', '1', 'Points_Y (segment_0)', '1', 'Points_Z (segment_0)', '1', 'Pressure (segment_0)', '1', 'arc_length (segment_0)', '1']
        plotOnSortedLines1Display.SeriesLineThickness = ['Points_Magnitude (segment_0)', '2', 'Points_X (segment_0)', '2', 'Points_Y (segment_0)', '2', 'Points_Z (segment_0)', '2', 'Pressure (segment_0)', '2', 'arc_length (segment_0)', '2']
        plotOnSortedLines1Display.SeriesMarkerStyle = ['Points_Magnitude (segment_0)', '0', 'Points_X (segment_0)', '0', 'Points_Y (segment_0)', '0', 'Points_Z (segment_0)', '0', 'Pressure (segment_0)', '0', 'arc_length (segment_0)', '0']
        plotOnSortedLines1Display.SeriesMarkerSize = ['Points_Magnitude (segment_0)', '4', 'Points_X (segment_0)', '4', 'Points_Y (segment_0)', '4', 'Points_Z (segment_0)', '4', 'Pressure (segment_0)', '4', 'arc_length (segment_0)', '4']

        # update the view to ensure updated data information
        renderView1.Update()

        # Properties modified on plotOnSortedLines1Display
        plotOnSortedLines1Display.XArrayName = 'Points_Y'

        # Export CSV
        export_path = os.path.join(folder, name_out_file+"_"+f'{radial_pos:.3f}m_{current_angle:04d}deg.csv')
        ExportView(export_path, view=lineChartView1, RealNumberPrecision=12)
        Delete(lineChartView1)
        lineChartView1 = None
        print(f"Exported: {export_path}")

if __name__ == "__main__":
    folder = "C:/Users/hagag/TUM/MA/13_Analysis_Optimal_Results/07_Optimal_multi_objective/04_Point_post"
    std_namefile = "post_results_viz_no_wake"
    initial_step = 216
    angle_step = 5
    angles = np.array([360])
    # angles = np.array([0, 10, 20 , 30, 40, 50, 60 ,70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180])
    # angles = np.array([190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350])
    inclination_angle = -5
    folder_out = os.path.join(folder, "pressure_dists") 
    name_out = "pressure_dist"
    
    if not(os.path.isdir(folder_out)):
        os.mkdir(folder_out)
    
    name_out = os.path.join(folder_out, name_out)
    radial_pos1 = np.array([0.2    , 0.31875, 0.4375 , 0.55625, 0.675  , 0.79375, 0.9125,
       1.03125, 1.15   , 1.26875, 1.3875 , 1.50625, 1.625  , 1.74375,
       1.8625 , 1.98125, 2.1    ])
    for radial_pos in radial_pos1:
        run_pressure_analysis(folder, std_namefile, initial_step, angle_step, angles, inclination_angle, radial_pos, name_out)
        
    # [0.2    , 0.31875, 0.4375 , 0.55625, 0.675  , 0.79375, 0.9125,
    #    1.03125, 1.15   , 1.26875, 1.3875 , 1.50625, 1.625  , 1.74375,
    #    1.8625 , 1.98125, 2.1    ]