# Architecture — Unified Urban Infrastructure AI Platform

## 1. Layered overview

The platform is a four-layer stack. Every layer talks only to the layer directly above or below it — a client app never calls a database directly, and a service never talks to another service's data store.

```
Client layer        Consumer portal | Department portal | Admin portal
                              |
API gateway          Auth, routing, rate limiting (JWT / OAuth2 / RBAC)
                              |
Service layer   EcoWatt API | Waste API | AI engine | Notify service
                              |
Data layer          PostgreSQL | MongoDB | Redis
```

External systems (State EB databases, Weather APIs, SMS/WhatsApp gateways) never talk to the frontend directly — they sit behind the `integration-gateway` and `notification-service`, which the relevant domain service calls internally.

## 2. Why two domain services, not one

`ecowatt-api` (electricity) and `segregation-api` (waste) are deliberately separate services rather than one combined "utilities" service:

- They have different data shapes (billing/tariff records vs. QR-scan compliance events) and different write patterns (electricity is read-heavy analytics, waste is write-heavy event ingestion from collectors).
- They can be deployed, scaled, and released independently — a spike in QR-scan traffic during a waste-collection drive shouldn't affect billing API latency.
- It keeps the pattern open for future utility modules (water, traffic) to be added as new services without touching existing ones.

They share the same `auth-service`, `ai-engine`, and `notification-service` rather than duplicating that logic.

## 3. Data ownership

| Store | Owns | Written by |
|---|---|---|
| PostgreSQL | Consumer accounts, service connections, bills, payments, tariffs | `ecowatt-api`, `auth-service` |
| MongoDB | Consumption logs, weather snapshots, QR scan events, AI recommendation history, notification logs | `ecowatt-api`, `segregation-api`, `ai-engine`, `notification-service` |
| Redis | Sessions, rate-limit counters, cached dashboard aggregates | `auth-service`, all services (cache-aside) |

PostgreSQL is used where transactional integrity matters (money, account state). MongoDB is used for high-volume, schema-flexible event and log data that feeds analytics and the AI engine.

## 4. Request flow — example

**Consumer opens the AI Energy Assistant tab:**

1. `consumer-portal` sends a request to the API gateway with the user's JWT.
2. Gateway validates the token via `auth-service`, then routes to `ecowatt-api`.
3. `ecowatt-api` reads the consumer's recent consumption from MongoDB and current tariff from PostgreSQL.
4. `ecowatt-api` calls `ai-engine` with that data plus a weather lookup (via `integration-gateway`) to get a recommendation and estimated saving.
5. Response flows back through the gateway to the portal.

**Collector scans a household's waste QR sticker:**

1. Collector's mobile web app sends the scan event to the gateway.
2. Gateway routes to `segregation-api`, which writes the event to MongoDB.
3. `segregation-api` triggers `ai-engine` to update the ward's contamination-rate aggregate.
4. If the household is non-compliant, `segregation-api` calls `notification-service` to queue a WhatsApp reminder.

## 5. Cross-cutting concerns

- **Auth**: every service trusts a signed JWT validated once at the gateway; services never re-implement login.
- **Observability**: each service exposes `/health`; logs and metrics ship to a shared collector (added under `infrastructure/` as the platform matures).
- **Config**: environment variables only (see `.env.example`), no secrets committed to the repo.
- **Contracts**: request/response shapes for each service are documented in `docs/api-specs/`, so frontend and backend teams can work against a shared contract before either side is fully built.

## 6. Extending with a new utility module

To add a new utility (e.g. water):

1. Create `services/water-api` following the same `src/{controllers,models,routes,middleware,services,config}` layout as `ecowatt-api`.
2. Add its tables/collections under `database/postgres` or `database/mongodb` as appropriate.
3. Register its routes behind the existing API gateway — no gateway code changes needed beyond a routing entry.
4. Reuse `auth-service`, `ai-engine`, and `notification-service` rather than duplicating them.
5. Add a "My water connections" section to `consumer-portal` and a matching section to `department-portal` / `admin-portal`.
