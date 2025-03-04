# trace generated using paraview version 5.10.0
#import paraview
#paraview.compatibility.major = 5
#paraview.compatibility.minor = 10

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# find source
post_visual_pressure_mesh_no_wake = FindSource('post_visual_pressure_mesh_no_wake-*')

# create a new 'Cell Data to Point Data'
cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1', Input=post_visual_pressure_mesh_no_wake)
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
cellDatatoPointData1Display.ScaleFactor = 0.22860000133514405
cellDatatoPointData1Display.SelectScaleArray = 'None'
cellDatatoPointData1Display.GlyphType = 'Arrow'
cellDatatoPointData1Display.GlyphTableIndexArray = 'None'
cellDatatoPointData1Display.GaussianRadius = 0.011430000066757203
cellDatatoPointData1Display.SetScaleArray = ['POINTS', 'Pressure']
cellDatatoPointData1Display.ScaleTransferFunction = 'PiecewiseFunction'
cellDatatoPointData1Display.OpacityArray = ['POINTS', 'Pressure']
cellDatatoPointData1Display.OpacityTransferFunction = 'PiecewiseFunction'
cellDatatoPointData1Display.DataAxesGrid = 'GridAxesRepresentation'
cellDatatoPointData1Display.PolarAxes = 'PolarAxesRepresentation'
cellDatatoPointData1Display.ScalarOpacityUnitDistance = 0.1747897024301546
cellDatatoPointData1Display.OpacityArrayName = ['POINTS', 'Pressure']

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
cellDatatoPointData1Display.ScaleTransferFunction.Points = [91899.359375, 0.0, 0.5, 0.0, 113962.5, 1.0, 0.5, 0.0]

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
cellDatatoPointData1Display.OpacityTransferFunction.Points = [91899.359375, 0.0, 0.5, 0.0, 113962.5, 1.0, 0.5, 0.0]

# hide data in view
Hide(post_visual_pressure_mesh_no_wake, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Slice'
slice1 = Slice(registrationName='Slice1', Input=cellDatatoPointData1)
slice1.SliceType = 'Plane'
slice1.HyperTreeGridSlicer = 'Plane'
slice1.SliceOffsetValues = [0.0]

# init the 'Plane' selected for 'SliceType'
slice1.SliceType.Origin = [0.0, 0.0, -0.001186979003250599]

# init the 'Plane' selected for 'HyperTreeGridSlicer'
slice1.HyperTreeGridSlicer.Origin = [0.0, 0.0, -0.001186979003250599]

# Properties modified on slice1.SliceType
slice1.SliceType.Origin = [0.635, 0.0, -0.001186979003250599]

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
slice1Display.ScaleFactor = 0.01713542528450489
slice1Display.SelectScaleArray = 'None'
slice1Display.GlyphType = 'Arrow'
slice1Display.GlyphTableIndexArray = 'None'
slice1Display.GaussianRadius = 0.0008567712642252445
slice1Display.SetScaleArray = ['POINTS', 'Pressure']
slice1Display.ScaleTransferFunction = 'PiecewiseFunction'
slice1Display.OpacityArray = ['POINTS', 'Pressure']
slice1Display.OpacityTransferFunction = 'PiecewiseFunction'
slice1Display.DataAxesGrid = 'GridAxesRepresentation'
slice1Display.PolarAxes = 'PolarAxesRepresentation'

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
slice1Display.ScaleTransferFunction.Points = [99004.4921875, 0.0, 0.5, 0.0, 104899.2421875, 1.0, 0.5, 0.0]

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
slice1Display.OpacityTransferFunction.Points = [99004.4921875, 0.0, 0.5, 0.0, 104899.2421875, 1.0, 0.5, 0.0]

# hide data in view
Hide(cellDatatoPointData1, renderView1)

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

# update the view to ensure updated data information
renderView1.Update()

# Properties modified on plotOnSortedLines1Display
plotOnSortedLines1Display.XArrayName = 'Points_Y'

# Properties modified on lineChartView1
lineChartView1.LeftAxisUseCustomRange = 1

#================================================================
# addendum: following script captures some of the application
# state to faithfully reproduce the visualization during playback
#================================================================

#--------------------------------
# saving layout sizes for layouts

# layout/tab size in pixels
layout1.SetSize(1316, 520)

#-----------------------------------
# saving camera placements for views

# current camera placement for renderView1
renderView1.InteractionMode = '2D'
renderView1.CameraPosition = [0.9692080214537016, -0.0428385641425848, -0.001186979003250599]
renderView1.CameraFocalPoint = [0.6349999904632568, -0.0428385641425848, -0.001186979003250599]
renderView1.CameraViewUp = [0.0, 0.0, 1.0]
renderView1.CameraParallelScale = 0.08649940344654056

paraview.simple._DisableFirstRenderCameraReset()

# get active view
lineChartView1 = GetActiveViewOrCreate('XYChartView')

# export view
ExportView('/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/Pressure_dist_1250RPM_new_1.csv', view=lineChartView1, RealNumberPrecision=10)
#--------------------------------------------
# uncomment the following to render all views
# RenderAllViews()
# alternatively, if you want to write images, you can use SaveScreenshot(...).