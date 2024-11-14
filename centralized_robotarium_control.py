import numpy as np
import time
import requests
from robot_visualization import RobotariumVisualization
from world_specification import WorldSpecification
from world_visualization import display_grid, add_text_label, enable_path_trail, update_path_trail
from rps.robotarium import Robotarium

# Initialize Robotarium with a single persistent window
number_of_robots = 1
robotarium = Robotarium(number_of_robots=number_of_robots, show_figure=True, sim_in_real_time=True)

# Initialize Visualization Components
visualization = RobotariumVisualization(robotarium, robot_id="robot1")
visualization.configure_robot("robot1", {
    'shape': {'radius': 0.1, 'outline_thickness': 2.0, 'head_marker_size': 0.03},
    'colors': {'fill_color': 'blue', 'outline_color': 'black', 'head_marker_color': 'red'},
    'flash': {'flash_fill': True, 'flash_outline': True, 'fill_flash_speed': 'fast', 'outline_flash_speed': 'slow'},
    'transparency': 0.8,
    'flash_color': 'green'
})

# Enable path trail for the robot visualization
enable_path_trail("robot1", color='blue', trail_length=100)

# Initialize world specification with visualization
world = WorldSpecification(visualization)

# Define and add layers for world specification
world.add_layers_in_order(["Base", "Landmarks", "RestrictedZones"])

# Example feature addition in "RestrictedZones" layer
restricted_zone = [{'type': 'circle', 'radius': 0.1, 'center': (0.5, 0.5)}]
world.add_geometric_feature_to_layer("restricted_zone_1", restricted_zone, "RestrictedZones", {})

# Function to retrieve tasks from the blackboard
def get_tasks(robot_id):
    response = requests.get(f'http://localhost:5000/tasks?robot={robot_id}')
    if response.ok:
        return response.json()
    return []

# Centralized control loop for updating Robotarium and executing tasks
while True:
    # Retrieve tasks for "robot1"
    tasks = get_tasks("robot1")

    # Execute each task in the queue
    for task in tasks:
        print("\ntask: ", task,"\n\n")
        if task['action'] == 'move':
            target_location = task['location']
            position = np.array([target_location['x'], target_location['y']])

            # Update robot visualization for this task
            visualization.update_visualization(position)
            
            # Retrieve current poses before stepping the simulation
            positions = robotarium.get_poses()
            update_path_trail("robot1", positions[:2, 0], robotarium.axes)  # Update trail with current position
            
            # Step the simulation
            robotarium.step()
            time.sleep(0.1)

            # Mark task as completed on the blackboard
            requests.put(f'http://localhost:5000/tasks/{task["id"]}', json={'status': 'completed'})

    # Always retrieve poses and step outside the task loop
    positions = robotarium.get_poses()
    update_path_trail("robot1", positions[:2, 0], robotarium.axes)  # Update trail with current position
    
    # Final step to advance the simulation
    robotarium.step()
    time.sleep(0.1)

robotarium.call_at_scripts_end()
