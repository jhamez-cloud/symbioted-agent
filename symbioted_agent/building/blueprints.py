"""Saved designs, one JSON file each. Also remembers the last design built."""
import json
import re
from pathlib import Path

FOLDER = Path("blueprints")
last = []


def _path(name):
    if not re.fullmatch(r"[a-z0-9_]{1,30}", name):
        raise ValueError("blueprint names use letters, numbers and _")
    return FOLDER / f"{name}.json"


def save(name):
    if not last:
        raise ValueError("Build something first")
    FOLDER.mkdir(exist_ok=True)
    _path(name).write_text(json.dumps(last))


def load(name):
    if not _path(name).exists():
        raise ValueError(f"I have no design called {name}")
    return json.loads(_path(name).read_text())
