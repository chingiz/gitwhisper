from __future__ import annotations

import os
import sys
from dataclasses import dataclass, field
from pathlib import Path

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib

CONFIG_PATH = Path.home() / ".config" / "gitwhisper" / "config.toml"

DEFAULT_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai"
DEFAULT_MODEL = "gemini-2.5-flash"


@dataclass
class Config:
    api_key: str
    base_url: str = field(default=DEFAULT_BASE_URL)
    model: str = field(default=DEFAULT_MODEL)


class ConfigError(Exception):
    pass


def load_config() -> Config:
    file_values: dict = {}
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "rb") as f:
            file_values = tomllib.load(f)

    api_key = (
        file_values.get("api_key")
        or os.environ.get("GITWHISPER_API_KEY")
        or os.environ.get("GEMINI_API_KEY")
    )
    if not api_key:
        raise ConfigError(
            "No API key found. Set it in one of:\n"
            f"  1. {CONFIG_PATH} (api_key = \"...\")\n"
            "  2. GITWHISPER_API_KEY environment variable\n"
            "  3. GEMINI_API_KEY environment variable"
        )

    base_url = (
        file_values.get("base_url")
        or os.environ.get("GITWHISPER_BASE_URL")
        or DEFAULT_BASE_URL
    )
    model = (
        file_values.get("model")
        or os.environ.get("GITWHISPER_MODEL")
        or DEFAULT_MODEL
    )

    return Config(api_key=api_key, base_url=base_url, model=model)
