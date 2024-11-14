import numpy as np
import time
import requests
from robot_visualization import RobotariumVisualization
from world_specification import WorldSpecification
from world_visualization import display_grid, add_text_label, enable_path_trail, update_path_trail
from rps.robotarium import Robotarium

# Initialize Robotarium with one robot as an example
robotarium = Robotarium(number_of_robots=1, show_figure=True, sim_in_real_time=True)

# Initialize Robotarium Visualization for each robot
robot_id = "robot1"
visualization = RobotariumVisualization(robotarium, robot_id)
visualization.configure_robot(robot_id, {
    'shape': {'radius': 0.1, 'outline_thickness': 2.0, 'head_marker_size': 0.03},
    'colors': {'fill_color': 'blue', 'outline_color': 'black', 'head_marker_color': 'red'},
    'flash': {'flash_fill': True, 'flash_outline': True, 'fill_flash_speed': 'fast', 'outline_flash_speed': 'slow'},
    'transparency': 0.8,
    'flash_color': 'green'
})

# Enable path trail for visualization
enable_path_trail(robot_id, color='blue', trail_length=100)

def get_robot_tasks():
    # Retrieve tasks for the robot from the Blackboard
    response = requests.get(f'http://localhost:5000/tasks?robot={robot_id}')
    if response.ok:
        return response.json()
    return []

# Main loop to execute tasks retrieved from the Blackboard
while True:
    tasks = get_robot_tasks()

    for task in tasks:
        if task['action'] == 'move':
            target_location = task['location']
            position = np.array([target_location['x'], target_location['y']])

            # Update Robotarium visualization for each task
            visualization.update_visualization(position)
            robotarium.step()
            time.sleep(0.1)

            # Update task as completed in the Blackboard
            requests.put(f'http://localhost:5000/tasks/{task["id"]}', json={'status': 'completed'})

    # Visualize the path
    positions = robotarium.get_poses()
    update_path_trail(robot_id, positions[:2, 0])

    robotarium.step()
    time.sleep(0.1)

robotarium.call_at_scripts_end()
