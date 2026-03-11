import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv

from packages.shared.constants import API_PREFIX

load_dotenv()


@dataclass(frozen=True)
class Settings:
    app_name: str = "VPN2Net Control Server"
    api_prefix: str = os.getenv("API_PREFIX", API_PREFIX)
    debug: bool = os.getenv("DEBUG", "true").lower() == "true"
    host: str = os.getenv("CONTROL_SERVER_HOST", "127.0.0.1")
    port: int = int(os.getenv("CONTROL_SERVER_PORT", "8000"))
    log_level: str = "INFO"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
