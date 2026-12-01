from typing import Any, Dict, List, Optional, Callable

class DataProcessor:
    """Utility class for transforming data structures."""

    def __init__(self, items: List[Any]) -> None:
        self.items = items

    def filter_by_key(self, key: str, value: Any) -> List[Dict[str, Any]]:
        """Return list of dictionaries matching specific key-value pairs."""
        return [item for item in self.items if item.get(key) == value]

    def transform(self, func: Callable[[Any], Any]) -> List[Any]:
        """Apply a transformation function to all internal items."""
        return [func(item) for item in self.items]

def merge_configs(base: Dict[str, Any], overrides: Dict[str, Any]) -> Dict[str, Any]:
    """Deep merge two dictionaries for configuration management."""
    config = base.copy()
    for key, value in overrides.items():
        if isinstance(value, dict) and key in config:
            config[key] = merge_configs(config[key], value)
        else:
            config[key] = value
    return config

def safe_get(data: Dict[str, Any], path: str, default: Any = None) -> Any:
    """Retrieve nested dictionary value using dot notation."""
    keys = path.split('.')
    for key in keys:
        if isinstance(data, dict) and key in data:
            data = data[key]
        else:
            return default
    return data