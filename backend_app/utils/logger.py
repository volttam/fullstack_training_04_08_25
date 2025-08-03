import logging

# Create logger
logger = logging.getLogger("app_logger")
logger.setLevel(logging.DEBUG)  # Set level to DEBUG, INFO, WARNING, etc.

# Create console handler and set level
ch = logging.StreamHandler()
ch.setLevel(logging.DEBUG)

# Create formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Add formatter to handler
ch.setFormatter(formatter)

# Add handler to logger
logger.addHandler(ch)
