# Architecture

The platform uses a pragmatic service-oriented monorepo:

- React owns the browser experience and talks only to the backend API.
- Spring Boot owns authentication, persistence, validation, orchestration, and API contracts.
- FastAPI owns ML model loading and valuation inference.
- Docker Compose wires local service discovery through a private bridge network.
- Nginx provides a production-style reverse-proxy entrypoint.

The initial prediction flow is:

1. User submits property details in `apps/frontend`.
2. Frontend calls `POST /api/v1/predictions`.
3. Backend validates the request, persists the prediction, maps the DTO to the ML contract, and calls the ML service.
4. ML service returns a deterministic scaffolded valuation response.
5. Backend returns the result to the frontend and keeps the stored prediction record available for future expansion.
