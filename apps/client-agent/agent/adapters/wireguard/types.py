from dataclasses import dataclass


@dataclass
class CommandResult:
    command: list[str]
    executed: bool
    returncode: int
    stdout: str
    stderr: str
    dry_run: bool
