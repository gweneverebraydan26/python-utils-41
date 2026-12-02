"""General utility helper functions for common Python operations."""

import re
from typing import Any, Dict, Generator, Iterable, TypeVar, Optional

T = TypeVar('T')


def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '.') -> Dict[str, Any]:
    """Recursively flatten a nested dictionary with key separators."""
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else str(k)
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def chunk_iterable(iterable: Iterable[T], size: int) -> Generator[list[T], None, None]:
    """Yield successive chunks of a specified size from an iterable."""
    if size < 1:
        raise ValueError("Chunk size must be at least 1")
    
    chunk = []
    for item in iterable:
        chunk.append(item)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk


def safe_cast(value: Any, to_type: type, default: Any = None) -> Any:
    """Safely cast a value to a specified type, returning default on failure."""
    try:
        return to_type(value)
    except (ValueError, TypeError):
        return default


def slugify(text: str) -> str:
    """Convert text into a clean, URL-friendly slug."""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    return re.sub(r'^-+|-+$', '', text)
