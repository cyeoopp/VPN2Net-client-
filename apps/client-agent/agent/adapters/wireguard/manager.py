from dataclasses import asdict

from agent.adapters.wireguard.executor import execute


def create_interface(name: str, dry_run: bool = True) -> dict:
    # Potentially dangerous: wg-quick up <name>
    return asdict(execute(["wg-quick", "up", name], dry_run=dry_run))


def apply_config(interface_name: str, config_path: str, dry_run: bool = True) -> dict:
    # Potentially dangerous: wg setconf <interface> <config>
    return asdict(execute(["wg", "setconf", interface_name, config_path], dry_run=dry_run))


def get_status(interface_name: str, dry_run: bool = True) -> dict:
    return asdict(execute(["wg", "show", interface_name], dry_run=dry_run))


def shutdown_interface(interface_name: str, dry_run: bool = True) -> dict:
    # Potentially dangerous: wg-quick down <name>
    return asdict(execute(["wg-quick", "down", interface_name], dry_run=dry_run))
