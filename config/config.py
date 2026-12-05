"""Load Aether's YAML configuration."""

from pathlib import Path

import yaml

# main.py indexes these sections directly, so they always exist.
SECTIONS = ("system", "llm", "agent", "memory", "tools", "voice", "ui")


def load_config(path: str = "config/config.yaml") -> dict:
    """Read the YAML file at `path`. A missing file or section falls back to the code's own defaults."""
    file = Path(path)
    config = (yaml.safe_load(file.read_text(encoding="utf-8")) if file.is_file() else None) or {}
    if not isinstance(config, dict):
        raise ValueError(f"{path} must contain a YAML mapping, got {type(config).__name__}")
    for section in SECTIONS:
        if config.get(section) is None:
            config[section] = {}
    return config
