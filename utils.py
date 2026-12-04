import functools
import time
import logging
from typing import Callable, Any, Dict

# Configure basic logging for performance monitoring
logger = logging.getLogger('python-utils-41')

_memoization_cache: Dict[tuple, Any] = {}

def memoize_performance(func: Callable) -> Callable:
    """Decorator to cache function results to reduce redundant computation."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (func.__name__, args, frozenset(kwargs.items()))
        if key not in _memoization_cache:
            _memoization_cache[key] = func(*args, **kwargs)
        return _memoization_cache[key]
    return wrapper

def time_execution(func: Callable) -> Callable:
    """Decorator to log execution time of resource-intensive processes."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        duration = time.perf_counter() - start_time
        logger.debug(f"Function '{func.__name__}' execution time: {duration:.4f}s")
        return result
    return wrapper

def clear_cache() -> None:
    """Manual garbage collection of memoization cache entries."""
    _memoization_cache.clear()