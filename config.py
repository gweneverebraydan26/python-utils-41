import json
import os
from typing import Any, Dict, Optional


class ConfigLoader:
    """Loads configuration from JSON files with fallback to defaults and env overrides."""

    def __init__(self, defaults: Optional[Dict[str, Any]] = None):
        self.defaults = defaults or {}
        self.config: Dict[str, Any] = self.defaults.copy()

    def load_file(self, filepath: str) -> Dict[str, Any]:
        """Load configuration settings from a JSON file, merging with defaults."""
        merged = self.defaults.copy()
        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                file_config = json.load(f)
                merged.update(file_config)
        self.config = merged
        return self.config

    def load_with_env(self, filepath: Optional[str] = None, env_prefix: str = "APP_") -> Dict[str, Any]:
        """Load configuration and apply environment variable overrides."""
        if filepath:
            self.load_file(filepath)
        else:
            self.config = self.defaults.copy()

        for key in list(self.config.keys()):
            env_key = f"{env_prefix}{key.upper()}"
            if env_key in os.environ:
                raw_val = os.environ[env_key]
                current_type = type(self.config[key])
                if current_type == bool:
                    self.config[key] = raw_val.lower() in ("true", "1", "yes")
                elif current_type in (int, float):
                    self.config[key] = current_type(raw_val)
                else:
                    self.config[key] = raw_val

        return self.config

    def get(self, key: str, fallback: Any = None) -> Any:
        """Retrieve a configuration value by key with optional fallback."""
        return self.config.get(key, fallback)
