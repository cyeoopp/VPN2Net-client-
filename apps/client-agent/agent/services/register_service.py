from agent.adapters.storage.file_store import load_state, save_state
from agent.adapters.system.platform import get_platform_info
from agent.api.server_client import ServerClient
from packages.shared.models import DeviceRegisterRequest


def register() -> dict:
    info = get_platform_info()
    payload = DeviceRegisterRequest(
        device_name=info["device_name"],
        public_key=info["public_key"],
        platform=info["platform"],
    )
    client = ServerClient()
    result = client.register_device(payload.model_dump())

    state = load_state()
    state.update(
        {
            "device_name": payload.device_name,
            "device_id": result["device_id"],
            "allocated_ip": result["allocated_ip"],
            "status": result["status"],
            "last_action": "register",
        }
    )
    save_state(state)
    return result
