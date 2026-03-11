from pydantic import BaseModel


class DeviceRegisterIn(BaseModel):
    device_name: str
    public_key: str
    platform: str
