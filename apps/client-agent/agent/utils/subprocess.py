import subprocess

from agent.adapters.wireguard.types import CommandResult


# Dangerous network/system commands are intentionally dry-run by default.
def run_command(command: list[str], dry_run: bool = True, timeout: int = 15) -> CommandResult:
    if dry_run:
        return CommandResult(
            command=command,
            executed=False,
            returncode=0,
            stdout="[dry-run] command not executed",
            stderr="",
            dry_run=True,
        )

    completed = subprocess.run(command, capture_output=True, text=True, timeout=timeout, check=False)
    return CommandResult(
        command=command,
        executed=True,
        returncode=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
        dry_run=False,
    )
