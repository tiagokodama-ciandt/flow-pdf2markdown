"""
Configuration module for the application.

This module loads environment variables from a .env file and provides
configuration settings for the rest of the application.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Flow API configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "default-token")
