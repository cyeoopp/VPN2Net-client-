# VPN2Net Monorepo (Control Server + Client Agent)

This repository is a small VPN/networking project monorepo.

Current stage uses:
- Control server: FastAPI
- Client side: Python agent/CLI (not a second web server)
- Shared package for common models/constants

Reason for this split:
- Control plane and endpoint behavior evolve together but have different runtime roles.
- Agent is CLI-oriented and better suited for local execution and system integration.

## Repository Layout

- `apps/control-server`: FastAPI control plane
- `apps/client-agent`: Python CLI agent
- `packages/shared`: shared models/constants/errors
- `configs`: templates/generated/examples
- `third_party/wireguard`: upstream WireGuard source workspace

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Run Control Server

```bash
make run-server
```

## Run Client Agent

```bash
make run-client-help
cd apps/client-agent
PYTHONPATH=../.. python -m agent.main register
PYTHONPATH=../.. python -m agent.main pull-config
PYTHONPATH=../.. python -m agent.main apply-config
PYTHONPATH=../.. python -m agent.main status
```

## Current Stub/Dry-Run Scope

- In-memory storage on server (no real DB)
- Config generation is minimal template stub
- WireGuard apply/create/status/shutdown are dry-run wrappers (no network mutation)

## Recommended Next Step

Implement persistent storage for devices/config versions, then replace dry-run executor with guarded real command execution and audit logging.
