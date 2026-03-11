from pydantic import BaseModel


class ConfigGenerateIn(BaseModel):
    device_id: str
