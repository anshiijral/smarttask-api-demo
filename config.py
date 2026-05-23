import os

class Config:
    """
    Central configuration class for the SmartTask API.
    Values can be overridden using environment variables.
    """
    APP_NAME = "SmartTask API"
    VERSION = "1.0.0"
    DEFAULT_PRIORITY = os.getenv("DEFAULT_PRIORITY", "medium")
    MAX_TASK_TITLE_LENGTH = int(os.getenv("MAX_TASK_TITLE_LENGTH", "80"))
