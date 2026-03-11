import json
from pathlib import Path

from agent.core.constants import STATE_FILE


def _state_path() -> Path:
    return Path(__file__).resolve().parents[3] / STATE_FILE


def load_state() -> dict:
    path = _state_path()
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def save_state(state: dict) -> None:
    path = _state_path()
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
