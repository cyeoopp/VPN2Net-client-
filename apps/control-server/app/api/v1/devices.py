from fastapi import APIRouter

from app.schemas.device import DeviceRegisterIn
from app.services.device_service import list_devices, register_device
from packages.shared.models import DeviceRecord, DeviceRegisterResponse

router = APIRouter()


@router.post("/devices/register", response_model=DeviceRegisterResponse)
def register(payload: DeviceRegisterIn) -> DeviceRegisterResponse:
    return register_device(payload)


@router.get("/devices", response_model=list[DeviceRecord])
def get_devices() -> list[DeviceRecord]:
    return list_devices()
