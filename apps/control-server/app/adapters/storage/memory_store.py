from dataclasses import dataclass, field

from packages.shared.models import DeviceRecord


@dataclass
class MemoryStore:
    devices: dict[str, DeviceRecord] = field(default_factory=dict)
    next_id: int = 1


store = MemoryStore()
