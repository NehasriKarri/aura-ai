"""
AURA Settings

Central configuration for the AURA backend.
"""

import os
from pathlib import Path

from dotenv import load_dotenv


# ----------------------------
# Load .env
# ----------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


# ----------------------------
# AI Provider Settings
# ----------------------------

DEFAULT_PROVIDER = os.getenv(
    "AURA_DEFAULT_PROVIDER",
    "mock"
)

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)


# ----------------------------
# Conversation Settings
# ----------------------------

MAX_CONTEXT_MESSAGES = int(
    os.getenv(
        "MAX_CONTEXT_MESSAGES",
        "10"
    )
)


# ----------------------------
# Debug Settings
# ----------------------------

DEBUG = os.getenv(
    "AURA_DEBUG",
    "true"
).lower() == "true"