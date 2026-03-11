import requests

from agent.core.config import get_settings


class ServerClient:
    def __init__(self) -> None:
        settings = get_settings()
        self.base_url = f"http://{settings.server_host}:{settings.server_port}{settings.api_prefix}"

    def register_device(self, payload: dict) -> dict:
        response = requests.post(f"{self.base_url}/devices/register", json=payload, timeout=10)
        response.raise_for_status()
        return response.json()

    def generate_config(self, device_id: str) -> dict:
        response = requests.post(f"{self.base_url}/devices/{device_id}/generate-config", timeout=10)
        response.raise_for_status()
        return response.json()
