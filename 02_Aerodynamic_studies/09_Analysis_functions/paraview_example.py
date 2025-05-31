# trace generated using paraview version 5.13.1
#import paraview
#paraview.compatibility.major = 5
#paraview.compatibility.minor = 13

#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# find source
post_pressure_viz_no_wake0001vtu = FindSource('post_pressure_viz_no_wake-0001.vtu*')

# create a new 'Cell Data to Point Data'
cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1', Input=post_pressure_viz_no_wake0001vtu)

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')

# show data in view
cellDatatoPointData1Display = Show(cellDatatoPointData1, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
cellDatatoPointData1Display.Representation = 'Surface'

# hide data in view
Hide(post_pressure_viz_no_wake0001vtu, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Transform'
transform1 = Transform(registrationName='Transform1', Input=cellDatatoPointData1)

# toggle interactive widget visibility (only when running from the GUI)
ShowInteractiveWidgets(proxy=transform1.Transform)

# get animation scene
animationScene1 = GetAnimationScene()

# Properties modified on animationScene1
animationScene1.AnimationTime = 216.0

# get the time-keeper
timeKeeper1 = GetTimeKeeper()

# Properties modified on transform1
transform1.Transform = 'RotateAroundOriginTransform'

# Properties modified on transform1.Transform
transform1.Transform.Rotate = [0.0, -5.0, 0.0]

# show data in view
transform1Display = Show(transform1, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
transform1Display.Representation = 'Surface'

# hide data in view
Hide(cellDatatoPointData1, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Slice'
slice1 = Slice(registrationName='Slice1', Input=transform1)

# Properties modified on slice1.SliceType
slice1.SliceType.Origin = [1.9, 0.0, 0.018728047609329224]

# show data in view
slice1Display = Show(slice1, renderView1, 'GeometryRepresentation')

# trace defaults for the display properties.
slice1Display.Representation = 'Surface'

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

# get layout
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
plotOnSortedLines1Display.AttributeType = 'Point Data'

# Properties modified on plotOnSortedLines1Display
plotOnSortedLines1Display.XArrayName = 'Points_Y'

#================================================================
# addendum: following script captures some of the application
# state to faithfully reproduce the visualization during playback
#================================================================

#--------------------------------
# saving layout sizes for layouts

# layout/tab size in pixels
layout1.SetSize(1559, 1040)

#-----------------------------------
# saving camera placements for views

# current camera placement for renderView1
renderView1.CameraPosition = [-0.0002919435501098633, 0.0, 9.119704183948334]
renderView1.CameraFocalPoint = [-0.0002919435501098633, 0.0, 0.03279915452003479]
renderView1.CameraParallelScale = 2.3518640826539254


##--------------------------------------------
## You may need to add some code at the end of this python script depending on your usage, eg:
#
## Render all views to see them appears
# RenderAllViews()
#
## Interact with the view, usefull when running from pvpython
# Interact()
#
## Save a screenshot of the active view
# SaveScreenshot("path/to/screenshot.png")
#
## Save a screenshot of a layout (multiple splitted view)
# SaveScreenshot("path/to/screenshot.png", GetLayout())
#
## Save all "Extractors" from the pipeline browser
# SaveExtracts()
#
## Save a animation of the current active view
# SaveAnimation()
#
## Please refer to the documentation of paraview.simple
## https://www.paraview.org/paraview-docs/latest/python/paraview.simple.html
##--------------------------------------------