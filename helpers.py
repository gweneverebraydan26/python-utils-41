from typing import Any, Dict, List, Optional

def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """
    Flattens a nested dictionary into a single-level dictionary.

    Args:
        d: The dictionary to flatten.
        parent_key: The base string for keys.
        sep: The separator to use between keys.

    Returns:
        A flattened dictionary with joined keys.
    """
    items: List[tuple] = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def get_nested(data: Dict[str, Any], keys: List[str], default: Any = None) -> Any:
    """
    Retrieves a value from a nested dictionary using a list of keys.

    Args:
        data: The dictionary to traverse.
        keys: A list of keys defining the path.
        default: Value to return if the path does not exist.

    Returns:
        The value at the end of the path or the default value.
    """
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current