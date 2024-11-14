import yaml

class WorldSpecification:
    def __init__(self, visualizer):
        self.layers = {}
        self.visualizer = visualizer

    def add_layers_in_order(self, layer_names: list) -> None:
        for name in layer_names:
            self.layers[name] = []
        print(f"Layers added in order: {layer_names}")
        self.visualizer.display_layers(layer_names)

    def add_geometric_feature_to_layer(self, feature_id: str, primitives: list, layer_name: str, constraints: dict) -> None:
        if layer_name not in self.layers:
            raise Exception(f"Layer '{layer_name}' does not exist.")
        feature = {"id": feature_id, "primitives": primitives, "constraints": constraints}
        self.layers[layer_name].append(feature)
        print(f"Feature '{feature_id}' added to layer '{layer_name}'.")

    def save_world_to_yaml(self, filename: str, number_of_robots: int) -> None:
        data = {"number_of_robots": number_of_robots, **self.layers}
        with open(filename, 'w') as file:
            yaml.dump(data, file)
        print(f"World saved to {filename}")

    def load_world_from_yaml(self, filename: str) -> int:
        with open(filename, 'r') as file:
            data = yaml.safe_load(file)
        number_of_robots = data.get("number_of_robots", 1)
        self.add_layers_in_order([key for key in data.keys() if key != "number_of_robots"])
        for layer, features in data.items():
            if layer != "number_of_robots":
                for feature in features:
                    self.add_geometric_feature_to_layer(feature["id"], feature["primitives"], layer, feature["constraints"])
        return number_of_robots
