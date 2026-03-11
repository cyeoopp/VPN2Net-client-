#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../apps/client-agent"
PYTHONPATH=../.. python -m agent.main "$@"
