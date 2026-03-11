from pydantic import BaseModel


class LocalConfig(BaseModel):
    config_path: str
    version: int
