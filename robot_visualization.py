import numpy as np
import time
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
        self.fill_flash_speed = "medium"
        self.outline_flash_speed = "medium"
        self.flash_color = "yellow"
        self.transparency = 1.0
        self.flash_state = False
        self.robot_patch = None
        self.head_marker = None
    
    def configure_robot(self, robot_id: str, settings: dict) -> None:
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
            self.fill_flash_speed = settings['flash'].get('fill_flash_speed', self.fill_flash_speed)
            self.outline_flash_speed = settings['flash'].get('outline_flash_speed', self.outline_flash_speed)
        
        if 'transparency' in settings:
            self.transparency = settings['transparency']
        
        if 'flash_color' in settings:
            self.flash_color = settings['flash_color']
        
        # Initialize robot visualization with given settings
        self.draw_robot()

    def draw_robot(self):
        # Initial position (this will be updated in update_visualization)
        position = (0.5, 0.5)
        self.robot_patch = Circle(position, self.radius, facecolor=self.fill_color, 
                                  edgecolor=self.outline_color, linewidth=self.outline_thickness,
                                  alpha=self.transparency)
        self.robotarium.axes.add_patch(self.robot_patch)
        
        # Draw the head marker to indicate direction
        head_x = position[0] + self.radius * np.cos(np.pi / 4)
        head_y = position[1] + self.radius * np.sin(np.pi / 4)
        self.head_marker = Circle((head_x, head_y), self.head_marker_size, color=self.head_marker_color, alpha=self.transparency)
        self.robotarium.axes.add_patch(self.head_marker)

    def update_visualization(self, position):
        # If robot_patch hasn't been drawn yet, call draw_robot first
        if self.robot_patch is None or self.head_marker is None:
            self.draw_robot()
            return
        
        # Update flashing if enabled
        if self.flash_fill:
            self.robot_patch.set_facecolor(self.flash_color if self.flash_state else self.fill_color)
        if self.flash_outline:
            self.robot_patch.set_edgecolor(self.flash_color if self.flash_state else self.outline_color)
        
        # Move the robot patch and head marker to the new position
        self.robot_patch.center = position
        head_x = position[0] + self.radius * np.cos(np.pi / 4)
        head_y = position[1] + self.radius * np.sin(np.pi / 4)
        self.head_marker.center = (head_x, head_y)
        
        # Toggle flash state for next iteration
        self.flash_state = not self.flash_state

    def set_robot_shape_as_hockey_puck_with_head(self, robot_id: str, radius: float, outline_thickness: float, head_marker_size: float) -> None:
        self.radius = radius
        self.outline_thickness = outline_thickness
        self.head_marker_size = head_marker_size
        self.draw_robot()

    def set_robot_colors_with_head(self, robot_id: str, fill_color: str, outline_color: str, head_marker_color: str) -> None:
        self.fill_color = fill_color
        self.outline_color = outline_color
        self.head_marker_color = head_marker_color
        self.draw_robot()

    def set_outline_thickness(self, robot_id: str, thickness: float) -> None:
        self.outline_thickness = thickness
        self.draw_robot()

    def set_flash_color(self, robot_id: str, flash_color: str) -> None:
        self.flash_color = flash_color

    def set_flashing_mode(self, robot_id: str, flash_fill: bool, flash_outline: bool, fill_flash_speed: str = 'medium', outline_flash_speed: str = 'medium') -> None:
        self.flash_fill = flash_fill
        self.flash_outline = flash_outline
        self.fill_flash_speed = fill_flash_speed
        self.outline_flash_speed = outline_flash_speed

    def enable_flashing(self, robot_id: str, flash_fill: bool = True, flash_outline: bool = True, fill_flash_speed: str = 'medium', outline_flash_speed: str = 'medium') -> None:
        self.set_flashing_mode(robot_id, flash_fill, flash_outline, fill_flash_speed, outline_flash_speed)

    def disable_flashing(self, robot_id: str) -> None:
        self.flash_fill = False
        self.flash_outline = False

    def set_transparency_level(self, robot_id: str, transparency: float) -> None:
        self.transparency = transparency
        self.draw_robot()

# Example usage of the API in the Robotarium environment

from rps.robotarium import Robotarium

# Instantiate Robotarium
robotarium = Robotarium(number_of_robots=1, show_figure=True)

# Initialize visualization for a robot
robot_visualization = RobotariumVisualization(robotarium, robot_id="robot1")

# Configure robot visualization with dictionary settings
robot_settings = {
    'shape': {'radius': 0.1, 'outline_thickness': 2.0, 'head_marker_size': 0.03},
    'colors': {'fill_color': 'blue', 'outline_color': 'black', 'head_marker_color': 'red'},
    'flash': {'flash_fill': True, 'flash_outline': True, 'fill_flash_speed': 'fast', 'outline_flash_speed': 'slow'},
    'transparency': 0.8,
    'flash_color': 'green'
}
robot_visualization.configure_robot("robot1", robot_settings)

# Example robot position update loop
for _ in range(100):
    # Get the robot's current position from Robotarium
    positions = robotarium.get_poses()
    position = positions[:2, 0]  # Use the first robot's position
    
    # Update the visualization at each position
    robot_visualization.update_visualization(position)
    
    # Update Robotarium (required to apply the changes visually)
    robotarium.step()
    time.sleep(0.1)

# Finalize the Robotarium session
robotarium.call_at_scripts_end()
