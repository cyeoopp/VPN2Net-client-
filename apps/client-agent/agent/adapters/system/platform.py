import platform


def get_platform_info() -> dict:
    return {
        "device_name": platform.node() or "client-device",
        "public_key": "stub-public-key",
        "platform": platform.system().lower(),
    }
