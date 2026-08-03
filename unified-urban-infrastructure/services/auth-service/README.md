# auth-service

Shared authentication: JWT issuance, OAuth2, MFA, RBAC checks used by the gateway.

## Structure
- `src/controllers` – request handlers
- `src/models` – data models (Mongoose / Sequelize)
- `src/routes` – Express route definitions
- `src/middleware` – auth, validation, error handling
- `src/services` – business logic, external API calls
- `src/config` – environment and connection config
- `tests` – unit and integration tests
