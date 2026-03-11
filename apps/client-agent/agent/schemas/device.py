from pydantic import BaseModel


class LocalDevice(BaseModel):
    device_id: str
    device_name: str
    allocated_ip: str
