""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.interpolate import BSpline

class DraggablePoint:
    def __init__(self, point, ax, on_move_callback):
        self.point = point
        self.ax = ax
        self.on_move_callback = on_move_callback
        self.circle = Circle(point, 0.02, color='red', picker=True)
        self.ax.add_patch(self.circle)
        self.press = None
        self.connect()

    def connect(self):
        self.cid_press = self.circle.figure.canvas.mpl_connect('button_press_event', self.on_press)
        self.cid_release = self.circle.figure.canvas.mpl_connect('button_release_event', self.on_release)
        self.cid_motion = self.circle.figure.canvas.mpl_connect('motion_notify_event', self.on_motion)
        self.cid_pick = self.circle.figure.canvas.mpl_connect('pick_event', self.on_pick)
        self.cid_dblclick = self.circle.figure.canvas.mpl_connect('button_press_event', self.on_double_click)

    def on_pick(self, event):
        if event.artist == self.circle:
            self.press = (self.circle.center, event.mouseevent.xdata, event.mouseevent.ydata)

    def on_press(self, event):
        if event.inaxes != self.ax or self.press is None:
            return

    def on_motion(self, event):
        if self.press is None or event.inaxes != self.ax:
            return
        (x0, y0), xpress, ypress = self.press
        dx = event.xdata - xpress
        dy = event.ydata - ypress
        new_pos = (x0 + dx, y0 + dy)
        self.circle.center = new_pos
        self.on_move_callback()
        self.circle.figure.canvas.draw_idle()

    def on_release(self, event):
        self.press = None

    def on_double_click(self, event):
        if event.dblclick and event.inaxes == self.ax:
            dist = np.linalg.norm(np.array(self.circle.center) - np.array([event.xdata, event.ydata]))
            if dist < 0.03:
                self.circle.remove()
                self.on_move_callback(remove=self)
                self.circle.figure.canvas.draw_idle()

    def get_position(self):
        return self.circle.center

class InteractiveBSpline:
    def __init__(self, control_points, degree=3, num_points=100):
        self.degree = degree
        self.num_points = num_points
        self.fig, self.ax = plt.subplots(figsize=(6, 4))
        self.control_points = []
        self.draggables = []
        self.curve_line, = self.ax.plot([], [], 'b-', label='B-spline Curve')
        self.ax.set_title('Interactive B-spline Curve')
        self.ax.set_xlabel('X')
        self.ax.set_ylabel('Y')
        self.ax.grid(True)
        self.ax.legend()
        for point in control_points:
            self.add_point(point)
        self.fig.canvas.mpl_connect('button_press_event', self.on_add_point)
        self.draw()

    def bspline_curve(self):
        points = np.array([p.get_position() for p in self.draggables])
        n = len(points) - 1
        k = self.degree
        if n < k:
            return np.array([])
        t = np.concatenate(([0]*k, np.linspace(0, 1, n - k + 2), [1]*k))
        t = np.clip(t, 0, 1)  # Keep within [0,1]
        t_vals = np.linspace(0, 1, self.num_points)

        spline_x = BSpline(t, points[:, 0], k)(t_vals)
        spline_y = BSpline(t, points[:, 1], k)(t_vals)
        return np.vstack((spline_x, spline_y)).T

    def draw(self):
        curve = self.bspline_curve()
        if curve.size:
            self.curve_line.set_data(curve[:, 0], curve[:, 1])
        else:
            self.curve_line.set_data([], [])
        self.ax.relim()
        self.ax.autoscale_view()
        self.fig.canvas.draw_idle()

    def add_point(self, point):
        dp = DraggablePoint(point, self.ax, self.update_from_drag)
        self.draggables.append(dp)
        self.draw()

    def update_from_drag(self, remove=None):
        if remove:
            self.draggables.remove(remove)
        self.draw()

    def on_add_point(self, event):
        if event.dblclick and event.inaxes == self.ax:
            self.add_point([event.xdata, event.ydata])

# Initial control points
initial_control_points = [[0, 1], [0.25, 1.5], [0.75, 1.5], [1, 1]]
InteractiveBSpline(initial_control_points)
plt.show()