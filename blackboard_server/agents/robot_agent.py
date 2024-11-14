import requests
import json
import time
import numpy as np
from rps.robotarium import Robotarium

# Initialize Robotarium
robot_id = "robot1"
robotarium = Robotarium(number_of_robots=1, show_figure=True, sim_in_real_time=True)

def execute_task(robot_id):
    response = requests.get(f'http://localhost:5000/tasks?robot={robot_id}')
    if response.ok:
        tasks = response.json()
        for task in tasks:
            if task['action'] == 'move':
                target_location = task['location']
                move_to_location(np.array([target_location['x'], target_location['y']]))
                requests.put(f'http://localhost:5000/tasks/{task["id"]}', json={'status': 'completed'})
                print(f"Completed task {task['id']}")

def move_to_location(target_position):
    positions = robotarium.get_poses()
    robot_position = positions[:2, 0]
    direction = target_position - robot_position
    robotarium.set_velocities([0], direction * 0.1)  # Scaled for smooth movement
    robotarium.step()

if __name__ == "__main__":
    while True:
        execute_task(robot_id)
        time.sleep(0.1)

    robotarium.call_at_scripts_end()
