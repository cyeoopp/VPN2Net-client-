from pydantic import BaseModel


class DeviceRegisterRequest(BaseModel):
    device_name: str
    public_key: str
    platform: str


class DeviceRecord(BaseModel):
    device_id: str
    device_name: str
    public_key: str
    platform: str
    allocated_ip: str
    status: str


class DeviceRegisterResponse(BaseModel):
    device_id: str
    allocated_ip: str
    status: str


class GenerateConfigResponse(BaseModel):
    config_text: str
    version: int
