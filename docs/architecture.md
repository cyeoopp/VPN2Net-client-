# Architecture

## Roles

- Control server (`apps/control-server`): registration, device listing, config generation API.
- Client agent (`apps/client-agent`): local registration/pull/apply/status command flow.

## Why Monorepo

Shared protocol/model changes are frequent at this stage. Monorepo reduces drift and keeps server-agent contracts synchronized.

## Why Client Is Not FastAPI

Client is endpoint-side operational logic (CLI + local adapters), not a continuously exposed web service. This keeps footprint and attack surface smaller.

## Layering

- `api`: HTTP handlers and request mapping.
- `services`: use-case orchestration.
- `adapters`: integration boundary (storage/system/wireguard).
- `schemas`: local API payload models.
- `shared`: cross-app contracts/constants.
- `core`: config/logging/constants.
