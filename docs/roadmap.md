# Roadmap

## Phase 0: Project Skeleton
- monorepo structure
- control server + client agent + shared package

## Phase 1: Device Registration & Config Generation
- register/list devices
- server-side config text generation

## Phase 2: Client Pull & Apply
- pull generated config
- local apply flow with dry-run adapters

## Phase 3: Real WireGuard Execution
- guarded real command execution
- rollback and validation

## Phase 4: Status Reporting & Persistence
- client status report back to server
- persistent storage for devices/config versions

## Phase 5: Multi-Endpoint Expansion
- multiple agent platforms
- role-aware config and policy
