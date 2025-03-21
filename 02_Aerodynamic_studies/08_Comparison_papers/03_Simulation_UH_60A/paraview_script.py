# trace generated using paraview version 5.10.0
#import paraview
#paraview.compatibility.major = 5
#paraview.compatibility.minor = 10
import os
#### import the simple module from the paraview
from paraview.simple import *
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()
folder = '/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/UH_60A_Forward_flight_post'
name_std ='post_visual_pressure_mesh_no_wake-'
num_total_steps = 601
file_names = []
for num_file in range(1,num_total_steps+1):
    file_names.append(os.path.join(folder, name_std+f"{num_file:04d}.vtu"))

radial_pos = 7.07378316
#normal_vec = [0.995724698184582, 0.0, 0.09237058744656158]
normal_vec = [1, 0.0, 0]
step_angle = 3
num_steps = int(360/step_angle)
init_step = 480
post_visual_pressure_mesh_no_wake0 = XMLUnstructuredGridReader(registrationName='post_visual_pressure_mesh_no_wake-0*', FileName = file_names)
post_visual_pressure_mesh_no_wake0.CellArrayStatus = ['Pressure']

# get animation scene
animationScene1 = GetAnimationScene()

animationScene1.AnimationTime = init_step
# update animation scene based on data timesteps
animationScene1.UpdateAnimationUsingDataTimeSteps()
# get the time-keeper
timeKeeper1 = GetTimeKeeper()
# Properties modified on post_visual_pressure_mesh_no_wake0
post_visual_pressure_mesh_no_wake0.TimeArray = 'None'

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')

# show data in view
post_visual_pressure_mesh_no_wake0Display = Show(post_visual_pressure_mesh_no_wake0, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
post_visual_pressure_mesh_no_wake0Display.Representation = 'Surface'
post_visual_pressure_mesh_no_wake0Display.ColorArrayName = [None, '']
post_visual_pressure_mesh_no_wake0Display.SelectTCoordArray = 'None'
post_visual_pressure_mesh_no_wake0Display.SelectNormalArray = 'None'
post_visual_pressure_mesh_no_wake0Display.SelectTangentArray = 'None'
post_visual_pressure_mesh_no_wake0Display.OSPRayScaleFunction = 'PiecewiseFunction'
post_visual_pressure_mesh_no_wake0Display.SelectOrientationVectors = 'None'
post_visual_pressure_mesh_no_wake0Display.ScaleFactor = 1.6355567932128907
post_visual_pressure_mesh_no_wake0Display.SelectScaleArray = 'None'
post_visual_pressure_mesh_no_wake0Display.GlyphType = 'Arrow'
post_visual_pressure_mesh_no_wake0Display.GlyphTableIndexArray = 'None'
post_visual_pressure_mesh_no_wake0Display.GaussianRadius = 0.08177783966064453
post_visual_pressure_mesh_no_wake0Display.SetScaleArray = [None, '']
post_visual_pressure_mesh_no_wake0Display.ScaleTransferFunction = 'PiecewiseFunction'
post_visual_pressure_mesh_no_wake0Display.OpacityArray = [None, '']
post_visual_pressure_mesh_no_wake0Display.OpacityTransferFunction = 'PiecewiseFunction'
post_visual_pressure_mesh_no_wake0Display.DataAxesGrid = 'GridAxesRepresentation'
post_visual_pressure_mesh_no_wake0Display.PolarAxes = 'PolarAxesRepresentation'
post_visual_pressure_mesh_no_wake0Display.ScalarOpacityUnitDistance = 1.3948507889383783
post_visual_pressure_mesh_no_wake0Display.OpacityArrayName = ['CELLS', 'Pressure']

# reset view to fit data
renderView1.ResetCamera(False)

# get the material library
materialLibrary1 = GetMaterialLibrary()

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Cell Data to Point Data'
cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1', Input=post_visual_pressure_mesh_no_wake0)
cellDatatoPointData1.CellDataArraytoprocess = ['Pressure']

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
cellDatatoPointData1Display.ScaleFactor = 1.6355567932128907
cellDatatoPointData1Display.SelectScaleArray = 'None'
cellDatatoPointData1Display.GlyphType = 'Arrow'
cellDatatoPointData1Display.GlyphTableIndexArray = 'None'
cellDatatoPointData1Display.GaussianRadius = 0.08177783966064453
cellDatatoPointData1Display.SetScaleArray = ['POINTS', 'Pressure']
cellDatatoPointData1Display.ScaleTransferFunction = 'PiecewiseFunction'
cellDatatoPointData1Display.OpacityArray = ['POINTS', 'Pressure']
cellDatatoPointData1Display.OpacityTransferFunction = 'PiecewiseFunction'
cellDatatoPointData1Display.DataAxesGrid = 'GridAxesRepresentation'
cellDatatoPointData1Display.PolarAxes = 'PolarAxesRepresentation'
cellDatatoPointData1Display.ScalarOpacityUnitDistance = 1.3948507889383783
cellDatatoPointData1Display.OpacityArrayName = ['POINTS', 'Pressure']

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
cellDatatoPointData1Display.ScaleTransferFunction.Points = [59671.1875, 0.0, 0.5, 0.0, 161365.953125, 1.0, 0.5, 0.0]

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
cellDatatoPointData1Display.OpacityTransferFunction.Points = [59671.1875, 0.0, 0.5, 0.0, 161365.953125, 1.0, 0.5, 0.0]

# hide data in view
Hide(post_visual_pressure_mesh_no_wake0, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Transform'
transform1 = Transform(registrationName='Transform1', Input=cellDatatoPointData1)
transform1.Transform = 'Transform'

# Properties modified on transform1.Transform
transform1.Transform.Rotate = [0.0, 0.0, 0]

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
transform1Display.ScaleFactor = 1.6327854156494142
transform1Display.SelectScaleArray = 'None'
transform1Display.GlyphType = 'Arrow'
transform1Display.GlyphTableIndexArray = 'None'
transform1Display.GaussianRadius = 0.0816392707824707
transform1Display.SetScaleArray = ['POINTS', 'Pressure']
transform1Display.ScaleTransferFunction = 'PiecewiseFunction'
transform1Display.OpacityArray = ['POINTS', 'Pressure']
transform1Display.OpacityTransferFunction = 'PiecewiseFunction'
transform1Display.DataAxesGrid = 'GridAxesRepresentation'
transform1Display.PolarAxes = 'PolarAxesRepresentation'
transform1Display.ScalarOpacityUnitDistance = 1.392487299475068
transform1Display.OpacityArrayName = ['POINTS', 'Pressure']

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
transform1Display.ScaleTransferFunction.Points = [59671.1875, 0.0, 0.5, 0.0, 161365.953125, 1.0, 0.5, 0.0]

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
transform1Display.OpacityTransferFunction.Points = [59671.1875, 0.0, 0.5, 0.0, 161365.953125, 1.0, 0.5, 0.0]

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
slice1.SliceType.Origin = [0.0, 0.0, 0.0014122948050498962]

# init the 'Plane' selected for 'HyperTreeGridSlicer'
slice1.HyperTreeGridSlicer.Origin = [0.0, 0.0, 0.0014122948050498962]

# Properties modified on slice1.SliceType
slice1.SliceType.Origin = [0.0, 0.0, 0.0]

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
slice1Display.ScaleFactor = 0.5008798599243164
slice1Display.SelectScaleArray = 'None'
slice1Display.GlyphType = 'Arrow'
slice1Display.GlyphTableIndexArray = 'None'
slice1Display.GaussianRadius = 0.02504399299621582
slice1Display.SetScaleArray = ['POINTS', 'Pressure']
slice1Display.ScaleTransferFunction = 'PiecewiseFunction'
slice1Display.OpacityArray = ['POINTS', 'Pressure']
slice1Display.OpacityTransferFunction = 'PiecewiseFunction'
slice1Display.DataAxesGrid = 'GridAxesRepresentation'
slice1Display.PolarAxes = 'PolarAxesRepresentation'

# init the 'PiecewiseFunction' selected for 'ScaleTransferFunction'
slice1Display.ScaleTransferFunction.Points = [97172.0625, 0.0, 0.5, 0.0, 111350.4375, 1.0, 0.5, 0.0]

# init the 'PiecewiseFunction' selected for 'OpacityTransferFunction'
slice1Display.OpacityTransferFunction.Points = [97172.0625, 0.0, 0.5, 0.0, 111350.4375, 1.0, 0.5, 0.0]

# hide data in view
Hide(transform1, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# Properties modified on slice1.SliceType
slice1.SliceType.Origin = [radial_pos, 0.0, 0.0]
slice1.SliceType.Normal = normal_vec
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

ExportView(f'/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/UH_60A_Results/pressure_dist_000deg.csv', view=lineChartView1, RealNumberPrecision=12)
for step in range(init_step+1, init_step+num_steps+1):
    current_angle = int((step-init_step)*step_angle)
    print(step)
    # Properties modified on animationScene1
    
    # export view
    
    #================================================================
    # addendum: following script captures some of the application
    # state to faithfully reproduce the visualization during playback
    #================================================================
    
    #--------------------------------
    # saving layout sizes for layouts
    
    # layout/tab size in pixels
    layout1.SetSize(1316, 640)
    
    #-----------------------------------
    # saving camera placements for views
    
    # current camera placement for renderView1
    renderView1.CameraPosition = [-4.711456208092581, -44.101548880359765, 5.437970236104747]
    renderView1.CameraFocalPoint = [-1.6559086463029038e-20, -8.042984853471247e-20, 0.0014122948050498956]
    renderView1.CameraViewUp = [-0.19013191027169443, 0.14009851059176925, 0.9717109982018338]
    renderView1.CameraParallelScale = 11.56518819658881

    animationScene1.GoToNext()
    # set active source
    SetActiveSource(transform1)
    
    # toggle 3D widget visibility (only when running from the GUI)
    Show3DWidgets(proxy=transform1.Transform)
    
    # Properties modified on transform1.Transform
    transform1.Transform.Rotate = [0.0, 0.0, -current_angle]
    
    # update the view to ensure updated data information
    renderView1.Update()
    
    lineChartView1.Update()
    ExportView(f'/home/HT/ge92sos/Results/02_Aerodynamic_studies/03_Validation/UH_60A_Results/pressure_dist_{current_angle:03d}deg.csv', view=lineChartView1, RealNumberPrecision=12)