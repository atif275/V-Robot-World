import numpy as np
from matplotlib.patches import Circle

class RobotariumVisualization:
    def __init__(self, robotarium_instance, robot_id):
        self.robotarium = robotarium_instance
        self.robot_id = robot_id
        self.radius = 0.1
        self.outline_thickness = 1.0
        self.head_marker_size = 0.05
        self.fill_color = "blue"
        self.outline_color = "black"
        self.head_marker_color = "red"
        self.flash_fill = False
        self.flash_outline = False
        self.flash_color = "yellow"
        self.transparency = 1.0
        self.flash_state = False
        self.robot_patch = None
        self.head_marker = None
        self.draw_robot()

    def configure_robot(self, robot_id: str, settings: dict):
        if 'shape' in settings:
            self.radius = settings['shape'].get('radius', self.radius)
            self.outline_thickness = settings['shape'].get('outline_thickness', self.outline_thickness)
            self.head_marker_size = settings['shape'].get('head_marker_size', self.head_marker_size)
        if 'colors' in settings:
            self.fill_color = settings['colors'].get('fill_color', self.fill_color)
            self.outline_color = settings['colors'].get('outline_color', self.outline_color)
            self.head_marker_color = settings['colors'].get('head_marker_color', self.head_marker_color)
        if 'flash' in settings:
            self.flash_fill = settings['flash'].get('flash_fill', self.flash_fill)
            self.flash_outline = settings['flash'].get('flash_outline', self.flash_outline)
            self.flash_color = settings['flash'].get('flash_color', self.flash_color)
        self.transparency = settings.get('transparency', self.transparency)
        self.draw_robot()

    def draw_robot(self):
        position = (0.5, 0.5)
        self.robot_patch = Circle(position, self.radius, facecolor=self.fill_color, 
                                  edgecolor=self.outline_color, linewidth=self.outline_thickness, alpha=self.transparency)
        self.robotarium.axes.add_patch(self.robot_patch)
        head_x = position[0] + self.radius * np.cos(np.pi / 4)
        head_y = position[1] + self.radius * np.sin(np.pi / 4)
        self.head_marker = Circle((head_x, head_y), self.head_marker_size, color=self.head_marker_color, alpha=self.transparency)
        self.robotarium.axes.add_patch(self.head_marker)

    def update_visualization(self, position):
        if not self.robot_patch or not self.head_marker:
            self.draw_robot()
        if self.flash_fill:
            self.robot_patch.set_facecolor(self.flash_color if self.flash_state else self.fill_color)
        if self.flash_outline:
            self.robot_patch.set_edgecolor(self.flash_color if self.flash_state else self.outline_color)
        self.robot_patch.center = position
        head_x = position[0] + self.radius * np.cos(np.pi / 4)
        head_y = position[1] + self.radius * np.sin(np.pi / 4)
        self.head_marker.center = (head_x, head_y)
        self.flash_state = not self.flash_state

    def display_layers(self, layer_names):
        # Placeholder for displaying layer names, if needed
        for i, name in enumerate(layer_names):
            print(f"Displaying layer {i+1}: {name}")
