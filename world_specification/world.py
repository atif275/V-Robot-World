from world_specification.utiles.layer_not_found_error import LayerNotFoundError
import matplotlib.pyplot as plt
from matplotlib import patches
import numpy as np
import yaml
import os

class World:
    def __init__(self):
        self.layers = {}
        self.features = {}
        self.base_image = None

    def add_layers_in_order(self, layer_names: list) -> None:
        """
        Adds layers in the specified order.
        """
        for name in layer_names:
            if name not in self.layers:
                self.layers[name] = []

    def add_geometric_feature_to_layer(self, feature_id: str, primitives: list, layer_name: str, constraints: dict) -> None:
        """
        Adds a geometric feature with constraints to a specific layer. Raises an error if the layer does not exist.
        """
        if layer_name not in self.layers:
            raise LayerNotFoundError(layer_name, list(self.layers.keys()))
        
        feature = {
            'feature_id': feature_id,
            'primitives': primitives,
            'constraints': constraints
        }
        self.layers[layer_name].append(feature)
        self.features[feature_id] = feature

    def is_point_in_geometric_object(self, point: tuple, geometric_object_id: str) -> bool:
        """
        Checks if a given point is inside a specific geometric object.
        """
        feature = self.features.get(geometric_object_id)
        if not feature:
            return False

        for primitive in feature['primitives']:
            if primitive['type'] == 'circle':
                center = primitive['center']
                radius = primitive['radius']
                if (point[0] - center[0])**2 + (point[1] - center[1])**2 <= radius**2:
                    return True
        return False

    def get_geometric_features_for_point(self, point: tuple) -> list:
        """
        Returns a list of all geometric features that the point is inside.
        """
        containing_features = []
        for feature_id, feature in self.features.items():
            if self.is_point_in_geometric_object(point, feature_id):
                containing_features.append(feature_id)
        return containing_features

    def save_world_to_yaml(self, filename: str) -> None:
        """
        Saves the current world representation to a YAML file, converting tuples to lists.
        """
        # Ensure directory exists
        directory = os.path.dirname(filename)
        if not os.path.exists(directory):
            os.makedirs(directory)

        def convert_tuples_to_lists(data):
            if isinstance(data, dict):
                return {key: convert_tuples_to_lists(value) for key, value in data.items()}
            elif isinstance(data, (list, tuple)):
                return [convert_tuples_to_lists(item) for item in data]
            return data

        data_to_save = {
            'layers': convert_tuples_to_lists(self.layers),
            'features': convert_tuples_to_lists(self.features)
        }

        with open(filename, 'w') as file:
            yaml.dump(data_to_save, file)

    def load_world_from_yaml(self, filename: str) -> None:
        """
        Loads a world representation from a YAML file, converting lists back to tuples.
        """
        def convert_lists_to_tuples(data):
            if isinstance(data, dict):
                return {key: convert_lists_to_tuples(value) for key, value in data.items()}
            elif isinstance(data, list):
                return tuple(convert_lists_to_tuples(item) if isinstance(item, list) else item for item in data)
            return data

        with open(filename, 'r') as file:
            data = yaml.safe_load(file)

        self.layers = convert_lists_to_tuples(data.get('layers', {}))
        self.features = convert_lists_to_tuples(data.get('features', {}))

    def render_primitive(self, ax, primitive):
        """
        Renders a single primitive shape (e.g., circle) on the given axis.
        """
        if primitive['type'] == 'circle':
            circle = patches.Circle(primitive['center'], radius=primitive['radius'], edgecolor='blue', facecolor='lightblue', alpha=0.3)
            ax.add_patch(circle)

    def project_world_layers_as_background(self, ax):
        """
        Projects all defined world layers as the background on the given axis.
        """
        for layer_name, features in self.layers.items():
            for feature in features:
                for primitive in feature['primitives']:
                    self.render_primitive(ax, primitive)

    def set_base_layer_image(self, ax, image_path: str) -> None:
        """
        Sets an image as the base layer for the world on Robotarium's axes.
        
        Parameters:
        - ax: Robotarium's axes object where the image will be plotted.
        - image_path: Path to the image file.
        """
        try:
            self.base_image = plt.imread(image_path)
            ax.imshow(self.base_image, extent=[-1, 1, -1, 1], origin='upper', alpha=1)
        except FileNotFoundError:
            print(f"Error: Image file '{image_path}' not found.")
