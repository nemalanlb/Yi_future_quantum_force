# Unified Urban Infrastructure AI Platform

Monorepo for the two-pillar Unified Urban Infrastructure platform:
EcoWatt AI (electricity) and Segregation+ (waste), sharing one
architecture of client portals, an API gateway, a service layer,
and a data layer.

See `docs/architecture/ARCHITECTURE.md` for the full system design
and `docs/proposal/` for the original project proposal.

## Layout

- `apps/` – the three role-based frontends (consumer, department, admin)
- `services/` – backend microservices, one per domain, plus the AI engine
- `packages/` – code shared across apps and services (types, UI, utils)
- `database/` – migrations, schemas, and seed data for Postgres and MongoDB
- `infrastructure/` – Docker, Kubernetes, Terraform, CI/CD config
- `docs/` – architecture docs, API specs, and the original proposal
- `scripts/` – one-off and maintenance scripts

## Getting started

```bash
cp .env.example .env
npm install
docker compose up -d postgres mongodb redis
npm run dev
```
