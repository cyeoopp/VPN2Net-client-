from app.adapters.storage.memory_store import store
from app.schemas.device import DeviceRegisterIn
from packages.shared.constants import STATUS_REGISTERED
from packages.shared.models import DeviceRecord, DeviceRegisterResponse


def _allocate_ip(index: int) -> str:
    return f"10.66.66.{index + 1}/32"


def register_device(payload: DeviceRegisterIn) -> DeviceRegisterResponse:
    device_id = f"dev-{store.next_id}"
    allocated_ip = _allocate_ip(store.next_id)
    record = DeviceRecord(
        device_id=device_id,
        device_name=payload.device_name,
        public_key=payload.public_key,
        platform=payload.platform,
        allocated_ip=allocated_ip,
        status=STATUS_REGISTERED,
    )
    store.devices[device_id] = record
    store.next_id += 1
    return DeviceRegisterResponse(device_id=device_id, allocated_ip=allocated_ip, status=STATUS_REGISTERED)


def list_devices() -> list[DeviceRecord]:
    return list(store.devices.values())
