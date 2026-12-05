import json
import os
from typing import Any, Dict

def load_config(filepath: str, defaults: Dict[str, Any]) -> Dict[str, Any]:
    """Load configuration from JSON file with fallback defaults."""
    config = defaults.copy()

    if not os.path.exists(filepath):
        return config

    try:
        with open(filepath, 'r') as f:
            user_config = json.load(f)
            if isinstance(user_config, dict):
                config.update(user_config)
    except (json.JSONDecodeError, IOError):
        pass

    return config

def get_env_var(key: str, default: Any) -> Any:
    """Fetch environment variable with type-safe default."""
    val = os.getenv(key)
    if val is None:
        return default
    
    # Attempt to cast string env var to match default type
    try:
        return type(default)(val)
    except (ValueError, TypeError):
        return val

if __name__ == "__main__":
    # Example usage for configuration module
    defaults = {"host": "localhost", "port": 8080, "debug": False}
    settings = load_config("config.json", defaults)
    print(f"Active configuration: {settings}")