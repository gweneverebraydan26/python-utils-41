import json
from typing import Any, Dict, List, Optional
from pathlib import Path

def load_json(file_path: str) -> Dict[str, Any]:
    """Load and parse a JSON file safely."""
    path = Path(file_path)
    if not path.exists():
        return {}
    with path.open('r', encoding='utf-8') as f:
        return json.load(f)

def chunk_list(data: List[Any], size: int) -> List[List[Any]]:
    """Split a list into smaller chunks of fixed size."""
    if size <= 0:
        raise ValueError("Chunk size must be greater than zero.")
    return [data[i:i + size] for i in range(0, len(data), size)]

def sanitize_dict(data: Dict[str, Any], keys: List[str]) -> Dict[str, Any]:
    """Filter dictionary to include only specified keys."""
    return {k: v for k, v in data.items() if k in keys}

def format_byte_size(size_bytes: int) -> str:
    """Convert byte integer to human-readable string."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"