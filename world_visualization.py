import rps.robotarium as robotarium
from rps.utilities.transformations import *
from rps.utilities.barrier_certificates import *
from rps.utilities.controllers import *
import numpy as np
import matplotlib.pyplot as plt

# Instantiate Robotarium object
N = 1  # One robot
initial_conditions = np.array([[(-1.0)], [1.0], [0]])  # Start in the top-left corner
r = robotarium.Robotarium(number_of_robots=N, show_figure=True, initial_conditions=initial_conditions, sim_in_real_time=False)
r.set_robot_color('#00FF00')  # Set robot color to green

# Create controller
single_integrator_position_controller = create_si_position_controller()
si_barrier_cert = create_single_integrator_barrier_certificate_with_boundary()
si_to_uni_dyn, uni_to_si_states = create_si_to_uni_mapping()

# Display grid function to cover the entire visible area
def display_grid(show: bool, grid_size: float) -> None:
    if show:
        fig = plt.gcf()
        ax = r.axes
        ax.set_xlim(-1, 1)  # Ensure the x-axis is from -1 to 1
        ax.set_ylim(-1, 1)  # Ensure the y-axis is from -1 to 1
        
        # Calculate grid dimensions based on figure aspect ratio and specified grid_size
        x_range = ax.get_xlim()
        y_range = ax.get_ylim()
        grid_cols = int((x_range[1] - x_range[0]) / grid_size)
        grid_rows = int((y_range[1] - y_range[0]) / grid_size)
        
        # Draw the grid covering the entire window
        for row in range(grid_rows + 1):  # +1 to ensure coverage
            for col in range(grid_cols + 1):
                x = x_range[0] + col * grid_size
                y = y_range[1] - row * grid_size
                ax.add_patch(plt.Rectangle((x - grid_size / 2, y - grid_size / 2), 
                                           grid_size, grid_size, fill=None, 
                                           edgecolor='gray', linestyle='--'))
    else:
        # Clear existing grid patches if show is False
        r.axes.patches.clear()
        
    plt.draw()

def add_text_label(position: tuple, text: str, font_size: int, color: str) -> None:
    r.axes.text(position[0], position[1], text, fontsize=font_size, color=color)

path_trails = {}
def enable_path_trail(robot_id: str, color: str, trail_length: int = 100) -> None:
    path_trails[robot_id] = {'positions': [], 'color': color, 'trail_length': trail_length}

def disable_path_trail(robot_id: str) -> None:
    if robot_id in path_trails:
        del path_trails[robot_id]

def update_path_trail(robot_id: str, position: np.ndarray) -> None:
    if robot_id in path_trails:
        trail = path_trails[robot_id]
        trail['positions'].append(position)
        if len(trail['positions']) > trail['trail_length']:
            trail['positions'].pop(0)
        for pos in trail['positions']:
            r.axes.plot(pos[0], pos[1], 'o', color=trail['color'], markersize=2)

layers_visibility = {}

def show_layer(layer_name: str) -> None:
    layers_visibility[layer_name] = True

def hide_layer(layer_name: str) -> None:
    layers_visibility[layer_name] = False

def hide_robot(robot_id: str = None) -> None:
    if robot_id:
        r.hide_robot(robot_id)
    else:
        for i in range(N):
            r.hide_robot(f"robot{i+1}")

def show_robot(robot_id: str = None) -> None:
    if robot_id:
        r.show_robot(robot_id)
    else:
        for i in range(N):
            r.show_robot(f"robot{i+1}")

# Generate waypoints only at the beginning and end of each row, centered within each grid cell
def generate_waypoints(grid_size: float):
    x_range = (-1, 1)
    y_range = (-1, 1)
    grid_rows = int((y_range[1] - y_range[0]) / grid_size)
    waypoints = []
    
    for row in range(grid_rows):
        # Define y position for the center of the current row
        y = y_range[1] - row * grid_size - grid_size / 2
        
        # For even rows, move left to right; for odd rows, move right to left
        if row % 2 == 0:
            # Left to right movement, centered in the cells
            waypoints.append([x_range[0] + grid_size / 2, y])  # Start of row
            waypoints.append([x_range[1] - grid_size / 2, y])  # End of row
        else:
            # Right to left movement, centered in the cells
            waypoints.append([x_range[1] - grid_size / 2, y])  # Start of row
            waypoints.append([x_range[0] + grid_size / 2, y])  # End of row
        
        # Add a waypoint below the current end to move down to the next row
        if row < grid_rows - 1:  # No need to add a downward move after the last row
            next_y = y - grid_size
            waypoints.append([waypoints[-1][0], next_y])  # Vertical move downwards

    # Plot waypoints as dots on the screen for visualization
    for waypoint in waypoints:
        r.axes.plot(waypoint[0], waypoint[1], 'o', color='red', markersize=5)  # Red dots for waypoints

    return np.array(waypoints).T

# Generate waypoints and display grid
grid_size = 0.2
waypoints = generate_waypoints(grid_size)
goal_index = 0
display_grid(show=True, grid_size=grid_size)
add_text_label(position=(-1, 1), text="Start", font_size=12, color="blue")

# Main loop for robot grid traversal with path trail update
while goal_index < waypoints.shape[1]:
    x = r.get_poses()
    x_si = uni_to_si_states(x)

    goal_points = waypoints[:, goal_index:goal_index + 1]

    # Increase tolerance to ensure smooth movement
    if np.linalg.norm(x_si[:2, 0] - goal_points[:2, 0]) < 0.05:  # Tighter tolerance to reach waypoint
        print(f"Reached waypoint {goal_index + 1}: {goal_points.T}")  # Debugging output
        goal_index += 1

    # Debugging output to monitor robot's position and goal
    print(f"Current Position: {x_si[:2, 0]}, Goal Position: {goal_points[:2, 0]}")

    dxi = single_integrator_position_controller(x_si, goal_points)
    dxi = si_barrier_cert(dxi, x_si)
    dxu = si_to_uni_dyn(dxi, x)

    r.set_velocities(np.arange(N), dxu)
    r.step()

    update_path_trail("robot1", x[:2, 0])

r.call_at_scripts_end()
