import json
from pathlib import Path


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def load_character_data(filename: str = "example_wind_sigil.json") -> dict:
    path = project_root() / "data" / "characters" / filename
    if not path.exists():
        raise FileNotFoundError(f"Character data not found: {path}")

    with path.open("r", encoding="utf-8") as f:
        return json.load(f)
