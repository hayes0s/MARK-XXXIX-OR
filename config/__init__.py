import json
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
load_dotenv()

_CONFIG_PATH = Path(__file__).parent / "api_keys.json"


def get_config() -> dict:
    """
    Loads configuration from .env first.
    If values are missing, falls back to api_keys.json.
    """

    config = {}

    # Read existing JSON if available
    if _CONFIG_PATH.exists():
        with open(_CONFIG_PATH, "r", encoding="utf-8") as f:
            config = json.load(f)

    # Override with .env values if present
    config["gemini_api_key"] = os.getenv(
        "GEMINI_API_KEY",
        config.get("gemini_api_key", "")
    )

    config["openrouter_api_key"] = os.getenv(
        "OPENROUTER_API_KEY",
        config.get("openrouter_api_key", "")
    )

    config["os_system"] = os.getenv(
        "OS_SYSTEM",
        config.get("os_system", "windows")
    )

    return config


def get_os() -> str:
    return get_config().get("os_system", "windows").lower()


def is_windows():
    return get_os() == "windows"


def is_mac():
    return get_os() == "mac"


def is_linux():
    return get_os() == "linux"