from agent.adapters.storage.file_store import load_state, save_state
from agent.adapters.wireguard.manager import apply_config as wg_apply_config
from agent.core.config import get_settings
from agent.core.constants import DEFAULT_INTERFACE


def apply_config() -> dict:
    state = load_state()
    config_path = state.get("config_path")
    if not config_path:
        return {"error": "config_path not found, run pull-config first"}

    settings = get_settings()
    result = wg_apply_config(DEFAULT_INTERFACE, config_path, dry_run=settings.dry_run)

    state.update({"last_action": "apply-config", "last_apply_result": result})
    save_state(state)
    return result
