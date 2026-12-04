import time
import random
import functools
import logging
from typing import Callable, Any, Type, Tuple

logger = logging.getLogger(__name__)

def retry_network_op(
    max_retries: int = 3,
    initial_delay: float = 1.0,
    backoff_factor: float = 2.0,
    jitter: bool = True,
    exceptions: Tuple[Type[BaseException], ...] = (Exception,)
) -> Callable:
    """
    Decorator that retries a network operation with exponential backoff.
    
    :param max_retries: Maximum number of retry attempts.
    :param initial_delay: Initial delay between retries in seconds.
    :param backoff_factor: Multiplier applied to delay after each retry.
    :param jitter: Whether to add random jitter to delay.
    :param exceptions: Tuple of exception classes to catch and retry on.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            delay = initial_delay
            last_exception = None
            
            for attempt in range(1, max_retries + 2):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt > max_retries:
                        logger.error(f"Operation '{func.__name__}' failed after {max_retries} retries.")
                        raise last_exception
                    
                    sleep_time = delay
                    if jitter:
                        sleep_time += random.uniform(0, 0.5 * delay)
                    
                    logger.warning(
                        f"Attempt {attempt}/{max_retries} for '{func.__name__}' failed: {e}. "
                        f"Retrying in {sleep_time:.2f}s..."
                    )
                    time.sleep(sleep_time)
                    delay *= backoff_factor
            
            if last_exception:
                raise last_exception
        return wrapper
    return decorator