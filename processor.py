import logging

# Configure basic logging for the processor
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def validate_input(data):
    """Ensures input is a non-empty dictionary with string values."""
    if not isinstance(data, dict):
        raise ValueError("Input must be a dictionary")
    if not data:
        raise ValueError("Input dictionary cannot be empty")
    for key, value in data.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise TypeError(f"Invalid type for key '{key}': values must be strings")
    return True

def process_data_stream(stream):
    """Main processing loop with input validation."""
    for entry in stream:
        try:
            if validate_input(entry):
                logger.info(f"Processing: {entry}")
                # Execute core business logic here
        except (ValueError, TypeError) as e:
            logger.error(f"Validation failed: {e}")
            continue

if __name__ == "__main__":
    sample_stream = [{"task": "clean"}, {"invalid": 123}, {}, "not a dict"]
    process_data_stream(sample_stream)