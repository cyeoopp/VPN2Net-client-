from agent.utils.subprocess import run_command


# Explicitly keep operations safe unless dry_run is disabled by config.
def execute(command: list[str], dry_run: bool = True):
    return run_command(command=command, dry_run=dry_run)
