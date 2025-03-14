# trace generated using paraview version 5.10.0
#import paraview
#paraview.compatibility.major = 5
#paraview.compatibility.minor = 10

#### import the simple module from the paraview
from paraview.simple import *
import numpy as np

folder = '/scratch/ge92sos/Results/02_Aerodynamic_studies/03_Validation/angle_12_rpm_1750_post_new/post_visual_pressure_mesh_no_wake-0721.vtu'
#### disable automatic camera reset on 'Show'
paraview.simple._DisableFirstRenderCameraReset()

# create a new 'XML Unstructured Grid Reader'
post_visual_pressure_mesh_no_wake0361vtu = XMLUnstructuredGridReader(registrationName='post_visual_pressure_mesh_no_wake-0721.vtu', FileName=[folder])

# Properties modified on post_visual_pressure_mesh_no_wake0361vtu
post_visual_pressure_mesh_no_wake0361vtu.TimeArray = 'None'

# get active view
renderView1 = GetActiveViewOrCreate('RenderView')

# show data in view
post_visual_pressure_mesh_no_wake0361vtuDisplay = Show(post_visual_pressure_mesh_no_wake0361vtu, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
post_visual_pressure_mesh_no_wake0361vtuDisplay.Representation = 'Surface'

# reset view to fit data
renderView1.ResetCamera(False)

# get the material library
materialLibrary1 = GetMaterialLibrary()

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Cell Data to Point Data'
cellDatatoPointData1 = CellDatatoPointData(registrationName='CellDatatoPointData1', Input=post_visual_pressure_mesh_no_wake0361vtu)

# show data in view
cellDatatoPointData1Display = Show(cellDatatoPointData1, renderView1, 'UnstructuredGridRepresentation')

# trace defaults for the display properties.
cellDatatoPointData1Display.Representation = 'Surface'

# hide data in view
Hide(post_visual_pressure_mesh_no_wake0361vtu, renderView1)

# update the view to ensure updated data information
renderView1.Update()

# create a new 'Slice'
slice1 = Slice(registrationName='Slice1', Input=cellDatatoPointData1)
pos_radius_vector = [0.635, 0.81788, 0.9398, 1.03124, 1.10236]
for index in range(len(pos_radius_vector)):
    pos_radial = pos_radius_vector[index]
# Properties modified on slice1.SliceType
    print(pos_radial)
    slice1.SliceType.Origin = [pos_radial, 0.0, 0.0]
    
    # show data in view
    slice1Display = Show(slice1, renderView1, 'GeometryRepresentation')
    
    # trace defaults for the display properties.
    slice1Display.Representation = 'Surface'
    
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
    
    ExportView(f'/home/HT/ge92sos/master_thesis_gabriel_haga/02_Aerodynamic_studies/08_Comparison_papers/02_Simulation/new_data_results/Pressure_dist_12deg_1750RPM_pos_'+str(pos_radial)+'.csv', view=lineChartView1, RealNumberPrecision=12)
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
    renderView1.CameraPosition = [0.0, 0.0, 4.436960438527864]
    renderView1.CameraFocalPoint = [0.0, 0.0, -0.006759944371879101]
    renderView1.CameraParallelScale = 1.1501194662047194
    
    #--------------------------------------------
    # uncomment the following to render all views
    # RenderAllViews()
    # alternatively, if you want to write images, you can use SaveScreenshot(...).