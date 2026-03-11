from pathlib import Path

from agent.adapters.storage.file_store import load_state, save_state
from agent.api.server_client import ServerClient
from agent.core.config import get_settings


def pull_config() -> dict:
    state = load_state()
    device_id = state.get("device_id")
    if not device_id:
        return {"error": "device_id not found, run register first"}

    client = ServerClient()
    result = client.generate_config(device_id)

    settings = get_settings()
    target = Path(settings.client_config_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(result["config_text"], encoding="utf-8")

    state.update({"config_path": str(target), "config_version": result["version"], "last_action": "pull-config"})
    save_state(state)

    return {"config_path": str(target), "version": result["version"]}
