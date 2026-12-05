import functools
import time
from typing import Callable, Any, Dict

_memoization_cache: Dict[tuple, Any] = {}

def memoize_with_expiry(ttl_seconds: int = 300) -> Callable:
    """Decorator for caching results with TTL expiration."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            key = (func.__name__, args, frozenset(kwargs.items()))
            now = time.time()
            
            if key in _memoization_cache:
                result, timestamp = _memoization_cache[key]
                if now - timestamp < ttl_seconds:
                    return result
            
            result = func(*args, **kwargs)
            _memoization_cache[key] = (result, now)
            return result
        return wrapper
    return decorator

def batch_process(items: list, batch_size: int = 100):
    """Generator to yield chunks for memory efficiency."""
    for i in range(0, len(items), batch_size):
        yield items[i:i + batch_size]

def fast_flatten(nested_list: list) -> list:
    """High-performance list flattening using extend."""
    flat = []
    for sublist in nested_list:
        flat.extend(sublist)
    return flat