from app.adapters.storage.memory_store import store
from packages.shared.models import GenerateConfigResponse


def generate_config(device_id: str) -> GenerateConfigResponse:
    device = store.devices.get(device_id)
    if not device:
        return GenerateConfigResponse(config_text="# device not found\n", version=0)

    config_text = (
        "[Interface]\n"
        f"# device_id = {device.device_id}\n"
        f"Address = {device.allocated_ip}\n"
        "PrivateKey = <client-private-key-placeholder>\n\n"
        "[Peer]\n"
        "PublicKey = <server-public-key-placeholder>\n"
        "Endpoint = <server-endpoint>:51820\n"
        "AllowedIPs = 0.0.0.0/0, ::/0\n"
        "PersistentKeepalive = 25\n"
    )
    return GenerateConfigResponse(config_text=config_text, version=1)
