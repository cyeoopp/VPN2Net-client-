from agent.adapters.storage.file_store import load_state


def get_status() -> dict:
    return load_state()
