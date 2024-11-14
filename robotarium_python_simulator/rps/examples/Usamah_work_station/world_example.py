import numpy as np
from matplotlib import patches
import matplotlib.pyplot as plt
from robotarium_python_simulator.rps.robotarium import Robotarium
from robotarium_python_simulator.rps.utilities.controllers import create_clf_unicycle_pose_controller
from robotarium_python_simulator.rps.utilities.barrier_certificates import create_unicycle_barrier_certificate
from .world_specification.world import * 


world = World()
world.add_layers_in_order(["Base", "RestrictedZones", "Landmarks"])

# Define a restricted zone with constraints
restricted_zone_feature = [{'type': 'circle', 'radius': 0.5, 'center': (0.5, 0.5)}]
constraints = {
    'min_linear_velocity': 0.1,
    'max_linear_velocity': 0.3,
    'min_altitude': 0.0,
    'max_altitude': 100.0,
    'min_angular_velocity': 0.1,
    'max_angular_velocity': 0.5
}
world.add_geometric_feature_to_layer("restricted_zone_1", restricted_zone_feature, "RestrictedZones", constraints)

# Initialize Robotarium with initial conditions
N = 3  # Number of robots
initial_conditions = np.array([[0.1, 0.1, -0.1], [0.1, -0.1, 0.0], [0, 0, 0]])
r = Robotarium(number_of_robots=N, show_figure=True, sim_in_real_time=True, initial_conditions=initial_conditions)

# Saving and loading world configuration from YAML
yaml_path = "conf/world_config.yaml"
world.save_world_to_yaml(yaml_path)
world.load_world_from_yaml(yaml_path)

# Set the base layer image and render the world layers on Robotarium's axes
world.set_base_layer_image(r.axes, "path_to_image.jpg")  # Replace "path_to_image.jpg" with an actual image path
world.project_world_layers_as_background(r.axes)

# Set up control and barrier certificates
controller = create_clf_unicycle_pose_controller()
barrier_cert = create_unicycle_barrier_certificate()

# Define target positions for each robot
target_positions = np.array([[0.5, 0.6, 0.4], [0.5, 0.4, 0.6], [0, 0, 0]])

# Main Robotarium simulation loop
for _ in range(1000):
    x = r.get_poses()
    dxu = controller(x, target_positions)
    dxu = barrier_cert(dxu, x)

    # Check if robots enter restricted zones and apply constraints
    for i in range(N):
        robot_position = (x[0, i], x[1, i])
        restricted_features = world.get_geometric_features_for_point(robot_position)
        if restricted_features:
            dxu[0, i] = np.clip(dxu[0, i], constraints['min_linear_velocity'], constraints['max_linear_velocity'])
            dxu[1, i] = np.clip(dxu[1, i], -constraints['max_angular_velocity'], constraints['max_angular_velocity'])

    # Set velocities and step forward in simulation
    r.set_velocities(np.arange(N), dxu)
    r.step()

# Finalize simulation
r.call_at_scripts_end()
