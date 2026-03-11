import argparse
import json
import pathlib
import sys

repo_root = pathlib.Path(__file__).resolve().parents[3]
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from agent.services.apply_service import apply_config
from agent.services.config_pull_service import pull_config
from agent.services.register_service import register
from agent.services.status_service import get_status


def main() -> None:
    parser = argparse.ArgumentParser(description="VPN2Net client agent")
    parser.add_argument("command", choices=["register", "pull-config", "apply-config", "status"])
    args = parser.parse_args()

    if args.command == "register":
        print(json.dumps(register(), ensure_ascii=False, indent=2))
    elif args.command == "pull-config":
        print(json.dumps(pull_config(), ensure_ascii=False, indent=2))
    elif args.command == "apply-config":
        print(json.dumps(apply_config(), ensure_ascii=False, indent=2))
    elif args.command == "status":
        print(json.dumps(get_status(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
