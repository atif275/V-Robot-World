
class LayerNotFoundError(Exception):
    """
    Custom error raised when attempting to add a geometric feature to a non-existing layer.
    
    Attributes:
        layer_name (str): The name of the missing layer.
        available_layers (list): A list of currently available layers.
    """
    
    def __init__(self, layer_name, available_layers=None):
        """
        Initializes the LayerNotFoundError with the missing layer name and optionally the available layers.
        
        Parameters:
            layer_name (str): The name of the missing layer.
            available_layers (list): A list of existing layers for suggestion (default is None).
        """
        self.layer_name = layer_name
        self.available_layers = available_layers
        super().__init__(self._generate_message())
    
    def _generate_message(self):
        """Generates a detailed error message."""
        message = f"Layer '{self.layer_name}' does not exist."
        if self.available_layers:
            message += f" Available layers: {', '.join(self.available_layers)}."
        return message
    
    def __str__(self):
        return self._generate_message()