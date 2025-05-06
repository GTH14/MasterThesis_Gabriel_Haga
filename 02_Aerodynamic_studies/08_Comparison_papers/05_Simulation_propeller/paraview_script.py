# trace generated using paraview version 5.10.0
#import paraview
#paraview.compatibility.major = 5
#paraview.compatibility.minor = 10
import os
import numpy as np
#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()
folder = '/scratch/ge92sos/Results/02_Aerodynamic_studies/03_Validation/propeller_Yang_no_add_twist_refined_post'
radial_pos = 0.07725
inclination_angle = -10
angles = np.array([0, 45, 90, 135, 180, 225, 270, 315])
initial_step = 290
step_angle = 5
steps = list(map(int, angles/step_angle+initial_step))
angles_list = list(map(int, angles))
for step, current_angle in zip(steps, angles_list):
    filename = [folder+f'/post_visual_pressure_mesh_no_wake-{step:04d}.vtu']
    # create a new 'XML Unstructured Grid Reader'
    results_pressure_vtu = XMLUnstructuredGridReader(registrationName=f'post_visual_pressure_mesh_no_wake.vtu', FileName=filename)
    results_pressure_vtu.CellArrayStatus = ['Pressure']
    
    # Properties modified on results_pressure_vtu
    results_pressure_vtu.TimeArray = 'None'
    
    # get active view
    renderView1 = GetActiveViewOrCreate('RenderView')
    
    # show data in view
    results_pressure_vtuDisplay = Show(results_pressure_vtu, renderView1, 'UnstructuredGridRepresentation')
    
    # trace defaults for the display properties.
    results_pressure_vtuDisplay.Representation = 'Surface'
    results_pressure_vtuDisplay.ColorArrayName = [None, '']
    results_pressure_vtuDisplay.SelectTCoordArray = 'None'
    results_pressure_vtuDisplay.SelectNormalArray = 'None'
    results_pressure_vtuDisplay.SelectTangentArray = 'None'
    results_pressure_vtuDisplay.OSPRayScaleFunction = 'PiecewiseFunction'
    results_pressure_vtuDisplay.SelectOrientationVectors = 'None'
    results_pressure_vtuDisplay.ScaleFactor = 0.020295411348342896
    results_pressure_vtuDisplay.SelectScaleArray = 'None'
    results_pressure_vtuDisplay.GlyphType = 'Arrow'
    results_pressure_vtuDisplay.GlyphTableIndexArray = 'None'
    results_pressure_vtuDisplay.GaussianRadius = 0.0010147705674171449
    results_pressure_vtuDisplay.SetScaleArray = [None, '']
    results_pressure_vtuDisplay.ScaleTransferFunction = 'PiecewiseFunction'
    results_pressure_vtuDisplay.OpacityArray = [None, '']
    results_pressure_vtuDisplay.OpacityTransferFunction = 'PiecewiseFunction'
    results_pressure_vtuDisplay.DataAxesGrid = 'GridAxesRepresentation'
    results_pressure_vtuDisplay.PolarAxes = 'PolarAxesRepresentation'
    results_pressure_vtuDisplay.ScalarOpacityUnitDistance = 0.01691475014709868
    results_pressure_vtuDisplay.OpacityArrayName = ['CELLS', 'Pressure']
    
    # reset view to fit data
    renderView1.ResetCamera(False)
    
    # get the material library
    materialLibrary1 = GetMaterialLibrary()
    
    # update the view to ensure updated data information
    renderView1.Update()
   # find source
    results_pressure_vtuDisplay = FindSource('post_visual_pressure_mesh_no_wake-0*')
    
    # create a new 'Cell Data to Point Data'
    cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1', Input=results_pressure_vtuDisplay)
    cellDatatoPointData1.CellDataArraytoprocess = ['Pressure']
    
    # get active view
    renderView1 = GetActiveViewOrCreate('RenderView')
    
    # show data in view
    cellDatatoPointData1Display = Show(cellDatatoPointData1, renderView1, 'UnstructuredGridRepresentation')
    
    # trace defaults for the display properties.
    cellDatatoPointData1Display.Representation = 'Surface'
    cellDatatoPointData1Display.ColorArrayName = [None, '']
    cellDatatoPointData1Display.SelectTCoordArray = 'None'
    cellDatatoPointData1Display.SelectNormalArray = 'None'
    cellDatatoPointData1Display.SelectTangentArray = 'None'
    cellDatatoPointData1Display.OSPRayScaleArray = 'Pressure'
    cellDatatoPointData1Display.OSPRayScaleFunction = 'PiecewiseFunction'
    cellDatatoPointData1Display.SelectOrientationVectors = 'None'
    cellDatatoPointData1Display.ScaleFactor = 0.020330075919628144
    cellDatatoPointData1Display.SelectScaleArray = 'None'
    cellDatatoPointData1Display.GlyphType = 'Arrow'
    cellDatatoPointData1Display.GlyphTableIndexArray = 'None'
    cellDatatoPointData1Display.GaussianRadius = 0.0010165037959814073
    cellDatatoPointData1Display.SetScaleArray = ['POINTS', 'Pressure']
    cellDatatoPointData1Display.ScaleTransferFunction = 'PiecewiseFunction'
    cellDatatoPointData1Display.OpacityArray = ['POINTS', 'Pressure']
    cellDatatoPointData1Display.OpacityTransferFunction = 'PiecewiseFunction'
    cellDatatoPointData1Display.DataAxesGrid = 'GridAxesRepresentation'
    cellDatatoPointData1Display.PolarAxes = 'PolarAxesRepresentation'
    cellDatatoPointData1Display.ScalarOpacityUnitDistance = 0.020124984724875703
    cellDatatoPointData1Display.OpacityArrayName = ['POINTS', 'Pressure']
    
    # init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
    cellDatatoPointData1Display.ScaleTransferFunction.Points = [93213.046875, 0.0, 0.5, 0.0, 104107.0234375, 1.0, 0.5, 0.0]
    
    # init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
    cellDatatoPointData1Display.OpacityTransferFunction.Points = [93213.046875, 0.0, 0.5, 0.0, 104107.0234375, 1.0, 0.5, 0.0]
    
    # hide data in view
    Hide(results_pressure_vtuDisplay, renderView1)
    
    # update the view to ensure updated data information
    renderView1.Update()
    
    # create a new 'Transform'
    transform1 = Transform(registrationName='Transform1', Input=cellDatatoPointData1)
    transform1.Transform = 'Transform'
    
    # toggle 3D widget visibility (only when running from the GUI)
    Show3DWidgets(proxy=transform1.Transform)
    
    # Properties modified on transform1
    transform1.Transform = 'RotateAroundOriginTransform'
    
    # Properties modified on transform1.Transform
    transform1.Transform.Rotate = [0.0, -inclination_angle, -current_angle]
    
    # show data in view
    transform1Display = Show(transform1, renderView1, 'UnstructuredGridRepresentation')
    
    # trace defaults for the display properties.
    transform1Display.Representation = 'Surface'
    transform1Display.ColorArrayName = [None, '']
    transform1Display.SelectTCoordArray = 'None'
    transform1Display.SelectNormalArray = 'None'
    transform1Display.SelectTangentArray = 'None'
    transform1Display.OSPRayScaleArray = 'Pressure'
    transform1Display.OSPRayScaleFunction = 'PiecewiseFunction'
    transform1Display.SelectOrientationVectors = 'None'
    transform1Display.ScaleFactor = 0.020622511208057404
    transform1Display.SelectScaleArray = 'None'
    transform1Display.GlyphType = 'Arrow'
    transform1Display.GlyphTableIndexArray = 'None'
    transform1Display.GaussianRadius = 0.0010311255604028703
    transform1Display.SetScaleArray = ['POINTS', 'Pressure']
    transform1Display.ScaleTransferFunction = 'PiecewiseFunction'
    transform1Display.OpacityArray = ['POINTS', 'Pressure']
    transform1Display.OpacityTransferFunction = 'PiecewiseFunction'
    transform1Display.DataAxesGrid = 'GridAxesRepresentation'
    transform1Display.PolarAxes = 'PolarAxesRepresentation'
    transform1Display.ScalarOpacityUnitDistance = 0.02007621737609569
    transform1Display.OpacityArrayName = ['POINTS', 'Pressure']
    
    # init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
    transform1Display.ScaleTransferFunction.Points = [93213.046875, 0.0, 0.5, 0.0, 104107.0234375, 1.0, 0.5, 0.0]
    
    # init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
    transform1Display.OpacityTransferFunction.Points = [93213.046875, 0.0, 0.5, 0.0, 104107.0234375, 1.0, 0.5, 0.0]
    
    # hide data in view
    Hide(cellDatatoPointData1, renderView1)
    
    # update the view to ensure updated data information
    renderView1.Update()
    
    # create a new 'Slice'
    slice1 = Slice(registrationName='Slice1', Input=transform1)
    slice1.SliceType = 'Plane'
    slice1.HyperTreeGridSlicer = 'Plane'
    slice1.SliceOffsetValues = [0.0]
    
    # init the 'Plane' selected for 'SliceType'
    slice1.SliceType.Origin = [0.0, 0.0, -0.000863279914483428]
    
    # init the 'Plane' selected for 'HyperTreeGridSlicer'
    slice1.HyperTreeGridSlicer.Origin = [0.0, 0.0, -0.000863279914483428]
    
    # Properties modified on slice1.SliceType
    slice1.SliceType.Origin = [radial_pos, 0.0, -0.000863279914483428]
    
    # show data in view
    slice1Display = Show(slice1, renderView1, 'GeometryRepresentation')
    
    # trace defaults for the display properties.
    slice1Display.Representation = 'Surface'
    slice1Display.ColorArrayName = [None, '']
    slice1Display.SelectTCoordArray = 'None'
    slice1Display.SelectNormalArray = 'None'
    slice1Display.SelectTangentArray = 'None'
    slice1Display.OSPRayScaleArray = 'Pressure'
    slice1Display.OSPRayScaleFunction = 'PiecewiseFunction'
    slice1Display.SelectOrientationVectors = 'None'
    slice1Display.ScaleFactor = 0.0016070668119937182
    slice1Display.SelectScaleArray = 'None'
    slice1Display.GlyphType = 'Arrow'
    slice1Display.GlyphTableIndexArray = 'None'
    slice1Display.GaussianRadius = 8.035334059968591e-05
    slice1Display.SetScaleArray = ['POINTS', 'Pressure']
    slice1Display.ScaleTransferFunction = 'PiecewiseFunction'
    slice1Display.OpacityArray = ['POINTS', 'Pressure']
    slice1Display.OpacityTransferFunction = 'PiecewiseFunction'
    slice1Display.DataAxesGrid = 'GridAxesRepresentation'
    slice1Display.PolarAxes = 'PolarAxesRepresentation'
    
    # init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
    slice1Display.ScaleTransferFunction.Points = [100388.890625, 0.0, 0.5, 0.0, 102273.8671875, 1.0, 0.5, 0.0]
    
    # init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
    slice1Display.OpacityTransferFunction.Points = [100388.890625, 0.0, 0.5, 0.0, 102273.8671875, 1.0, 0.5, 0.0]
    
    # hide data in view
    Hide(transform1, renderView1)
    
    # update the view to ensure updated data information
    renderView1.Update()
    
    # create a new 'Plot On Sorted Lines'
    plotOnSortedLines1 = PlotOnSortedLines(registrationName='PlotOnSortedLines1', Input=slice1)
    
    # Create a new 'Line Chart View'
    lineChartView1 = CreateView('XYChartView')
    
    # show data in view
    plotOnSortedLines1Display = Show(plotOnSortedLines1, lineChartView1, 'XYChartRepresentation')
    
    # trace defaults for the display properties.
    plotOnSortedLines1Display.UseIndexForXAxis = 0
    plotOnSortedLines1Display.XArrayName = 'arc_length'
    plotOnSortedLines1Display.SeriesVisibility = ['Pressure (1)']
    plotOnSortedLines1Display.SeriesLabel = ['arc_length (1)', 'arc_length (1)', 'Pressure (1)', 'Pressure (1)', 'Points_X (1)', 'Points_X (1)', 'Points_Y (1)', 'Points_Y (1)', 'Points_Z (1)', 'Points_Z (1)', 'Points_Magnitude (1)', 'Points_Magnitude (1)']
    plotOnSortedLines1Display.SeriesColor = ['arc_length (1)', '0', '0', '0', 'Pressure (1)', '0.8899977111467154', '0.10000762951094835', '0.1100022888532845', 'Points_X (1)', '0.220004577706569', '0.4899977111467155', '0.7199969481956207', 'Points_Y (1)', '0.30000762951094834', '0.6899977111467155', '0.2899977111467155', 'Points_Z (1)', '0.6', '0.3100022888532845', '0.6399938963912413', 'Points_Magnitude (1)', '1', '0.5000076295109483', '0']
    plotOnSortedLines1Display.SeriesPlotCorner = ['arc_length (1)', '0', 'Pressure (1)', '0', 'Points_X (1)', '0', 'Points_Y (1)', '0', 'Points_Z (1)', '0', 'Points_Magnitude (1)', '0']
    plotOnSortedLines1Display.SeriesLabelPrefix = ''
    plotOnSortedLines1Display.SeriesLineStyle = ['arc_length (1)', '1', 'Pressure (1)', '1', 'Points_X (1)', '1', 'Points_Y (1)', '1', 'Points_Z (1)', '1', 'Points_Magnitude (1)', '1']
    plotOnSortedLines1Display.SeriesLineThickness = ['arc_length (1)', '2', 'Pressure (1)', '2', 'Points_X (1)', '2', 'Points_Y (1)', '2', 'Points_Z (1)', '2', 'Points_Magnitude (1)', '2']
    plotOnSortedLines1Display.SeriesMarkerStyle = ['arc_length (1)', '0', 'Pressure (1)', '0', 'Points_X (1)', '0', 'Points_Y (1)', '0', 'Points_Z (1)', '0', 'Points_Magnitude (1)', '0']
    plotOnSortedLines1Display.SeriesMarkerSize = ['arc_length (1)', '4', 'Pressure (1)', '4', 'Points_X (1)', '4', 'Points_Y (1)', '4', 'Points_Z (1)', '4', 'Points_Magnitude (1)', '4']
    
    # get layout
    layout1 = GetLayoutByName("Layout #1")
    
    # add view to a layout so it's visible in UI
    AssignViewToLayout(view=lineChartView1, layout=layout1, hint=0)
    
    # Properties modified on plotOnSortedLines1Display
    plotOnSortedLines1Display.SeriesPlotCorner = ['Points_Magnitude (1)', '0', 'Points_X (1)', '0', 'Points_Y (1)', '0', 'Points_Z (1)', '0', 'Pressure (1)', '0', 'arc_length (1)', '0']
    plotOnSortedLines1Display.SeriesLineStyle = ['Points_Magnitude (1)', '1', 'Points_X (1)', '1', 'Points_Y (1)', '1', 'Points_Z (1)', '1', 'Pressure (1)', '1', 'arc_length (1)', '1']
    plotOnSortedLines1Display.SeriesLineThickness = ['Points_Magnitude (1)', '2', 'Points_X (1)', '2', 'Points_Y (1)', '2', 'Points_Z (1)', '2', 'Pressure (1)', '2', 'arc_length (1)', '2']
    plotOnSortedLines1Display.SeriesMarkerStyle = ['Points_Magnitude (1)', '0', 'Points_X (1)', '0', 'Points_Y (1)', '0', 'Points_Z (1)', '0', 'Pressure (1)', '0', 'arc_length (1)', '0']
    plotOnSortedLines1Display.SeriesMarkerSize = ['Points_Magnitude (1)', '4', 'Points_X (1)', '4', 'Points_Y (1)', '4', 'Points_Z (1)', '4', 'Pressure (1)', '4', 'arc_length (1)', '4']
    
    
    # Properties modified on plotOnSortedLines1Display
    plotOnSortedLines1Display.XArrayName = 'Points_Y'

    # export view
    ExportView(f'/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/propeller_Yang_results/pressure_dist_no_twist_{current_angle:04d}.csv', view=lineChartView1, RealNumberPrecision=12)