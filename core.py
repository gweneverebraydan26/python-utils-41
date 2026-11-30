from typing import Any, Dict, List, Union, Optional

def deep_get(data: Union[dict, list], path: str, default: Any = None) -> Any:
    """Retrieve nested dictionary values using dot-notation keys."""
    keys = path.split('.')
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key, default)
        elif isinstance(data, list) and key.isdigit():
            idx = int(key)
            data = data[idx] if 0 <= idx < len(data) else default
        else:
            return default
    return data

def sanitize_keys(data: Dict[str, Any], prefix: str = 'clean_') -> Dict[str, Any]:
    """Sanitize dictionary keys by adding a defined prefix."""
    return {f"{prefix}{k}": v for k, v in data.items()}

def chunk_list(data: List[Any], size: int) -> List[List[Any]]:
    """Split a flat list into smaller sub-lists."""
    if size <= 0:
        raise ValueError("Chunk size must be a positive integer")
    return [data[i:i + size] for i in range(0, len(data), size)]

def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """Flatten nested dictionary into a single level."""
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)