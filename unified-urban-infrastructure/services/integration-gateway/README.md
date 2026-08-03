# integration-gateway

Adapter layer for external systems: State EB databases and weather providers.

## Structure
- `src/controllers` – request handlers
- `src/models` – data models (Mongoose / Sequelize)
- `src/routes` – Express route definitions
- `src/middleware` – auth, validation, error handling
- `src/services` – business logic, external API calls
- `src/config` – environment and connection config
- `tests` – unit and integration tests
