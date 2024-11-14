import argparse
import yaml
from world_specification import WorldSpecification, RobotariumVisualization
from world_visualization import generate_waypoints, display_grid, add_text_label
from robot_visualization import RobotariumVisualization as RobotVis

def main():
    parser = argparse.ArgumentParser(description="Robotarium Control Interface")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Command to create a new world
    parser_create = subparsers.add_parser("create_world", help="Create a new world with specified layers")
    parser_create.add_argument("--layers", nargs='+', help="List of layers to add to the world")

    # Command to add a feature to a layer
    parser_add_feature = subparsers.add_parser("add_feature", help="Add a geometric feature to a specific layer")
    parser_add_feature.add_argument("--feature_id", required=True, help="ID for the geometric feature")
    parser_add_feature.add_argument("--layer_name", required=True, help="Name of the layer to add the feature to")
    parser_add_feature.add_argument("--primitives", type=str, help="Primitives as YAML-formatted list of dictionaries")
    parser_add_feature.add_argument("--constraints", type=str, help="Constraints as YAML-formatted dictionary")

    # Command to save the world to a YAML file
    parser_save_world = subparsers.add_parser("save_world", help="Save the current world configuration to a YAML file")
    parser_save_world.add_argument("--filename", required=True, help="Filename to save the world YAML data")
    parser_save_world.add_argument("--robots", type=int, required=True, help="Number of robots")

    # Command to load the world from a YAML file
    parser_load_world = subparsers.add_parser("load_world", help="Load the world configuration from a YAML file")
    parser_load_world.add_argument("--filename", required=True, help="Filename to load the world YAML data")

    # Command to display a grid on the Robotarium interface
    parser_display_grid = subparsers.add_parser("display_grid", help="Display a grid with specified size")
    parser_display_grid.add_argument("--grid_size", type=float, required=True, help="Grid cell size")

    # Command to generate waypoints and display them
    parser_generate_waypoints = subparsers.add_parser("generate_waypoints", help="Generate waypoints for a grid")
    parser_generate_waypoints.add_argument("--grid_size", type=float, required=True, help="Grid cell size")

    # Command to visualize the robot and update its position
    parser_visualize_robot = subparsers.add_parser("visualize_robot", help="Visualize a robot in Robotarium")
    parser_visualize_robot.add_argument("--robot_id", required=True, help="Robot ID for visualization")
    parser_visualize_robot.add_argument("--settings", type=str, help="Settings as YAML-formatted dictionary")

    args = parser.parse_args()

    # Example visualization and world instances
    number_of_robots = 5  # Modify as needed
    visualizer = RobotariumVisualization(number_of_robots=number_of_robots)
    world = WorldSpecification(visualizer)

    if args.command == "create_world":
        world.add_layers_in_order(args.layers)
        print(f"World with layers {args.layers} created.")

    elif args.command == "add_feature":
        primitives = yaml.safe_load(args.primitives)
        constraints = yaml.safe_load(args.constraints)
        world.add_geometric_feature_to_layer(args.feature_id, primitives, args.layer_name, constraints)
        print(f"Feature '{args.feature_id}' added to layer '{args.layer_name}'.")

    elif args.command == "save_world":
        world.save_world_to_yaml(args.filename, args.robots)
        print(f"World configuration saved to {args.filename}")

    elif args.command == "load_world":
        number_of_robots = world.load_world_from_yaml(args.filename)
        print(f"World configuration loaded from {args.filename} with {number_of_robots} robots")

    elif args.command == "display_grid":
        display_grid(True, args.grid_size)
        print("Grid displayed on Robotarium.")

    elif args.command == "generate_waypoints":
        waypoints = generate_waypoints(args.grid_size)
        print("Waypoints generated.")

    elif args.command == "visualize_robot":
        settings = yaml.safe_load(args.settings)
        robot_vis = RobotVis(visualizer.robotarium, args.robot_id)
        robot_vis.configure_robot(args.robot_id, settings)
        print(f"Robot '{args.robot_id}' visualized with specified settings.")

if __name__ == "__main__":
    main()
