import logging
from typing import Any, Callable, Optional

logger = logging.getLogger(__name__)

class OperationHandler:
    """Handles execution of callable tasks with robust error recovery."""
    
    def __init__(self, retries: int = 3):
        self.retries = retries

    def execute(self, func: Callable, *args: Any, **kwargs: Any) -> Optional[Any]:
        """Executes function with basic retry and exception handling logic."""
        attempts = 0
        while attempts <= self.retries:
            try:
                return func(*args, **kwargs)
            except ValueError as ve:
                logger.error(f"Invalid input data: {ve}")
                break
            except ConnectionError as ce:
                attempts += 1
                logger.warning(f"Connection failed, attempt {attempts}/{self.retries}: {ce}")
                if attempts > self.retries:
                    logger.critical("Max retries exceeded")
                    break
            except Exception as e:
                logger.error(f"Unexpected system failure: {e}")
                break
        return None

def safe_execute(func: Callable, *args, **kwargs) -> Any:
    """Wrapper for functional error handling approach."""
    handler = OperationHandler()
    return handler.execute(func, *args, **kwargs)