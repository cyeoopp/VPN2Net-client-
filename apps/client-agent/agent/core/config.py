import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv

from packages.shared.constants import API_PREFIX

load_dotenv()


@dataclass(frozen=True)
class Settings:
    server_host: str = os.getenv("CONTROL_SERVER_HOST", "127.0.0.1")
    server_port: int = int(os.getenv("CONTROL_SERVER_PORT", "8000"))
    api_prefix: str = os.getenv("API_PREFIX", API_PREFIX)
    client_config_path: str = os.getenv("CLIENT_CONFIG_PATH", "configs/generated/client.conf")
    dry_run: bool = os.getenv("DRY_RUN", "true").lower() == "true"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
