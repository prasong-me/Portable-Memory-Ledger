# Research Window 01 — Cloudflare Platform and OpenAI MCP
Date: 2026-12-15
Status: RESEARCHED — official documentation reviewed
Scope: Cloudflare hosting/runtime/storage/database integration and OpenAI ChatGPT MCP app integration.
This is a new additive research record. Existing documents and versions are retained.

## 1. Executive findings

1. Cloudflare's current recommended path for new React applications is React + Vite on Cloudflare Workers with Static Assets, not a new Pages-first implementation. Cloudflare's React guide explicitly describes this deployment model and its optional Worker API layer.
2. Cloudflare Containers are available for applications requiring a conventional runtime, filesystem, or language environment. This makes a containerized Python/FastAPI service a viable candidate, subject to plan, instance, networking, and operational limits.
3. PostgreSQL remains a separate managed database service. Cloudflare Hyperdrive accelerates and pools connections from Workers to an existing PostgreSQL database. The reviewed Hyperdrive examples are Worker-runtime integrations; do not assume a Hyperdrive binding can be consumed directly by a FastAPI process inside a Container. FastAPI should initially use a normal TLS PostgreSQL connection pool to the managed database unless a separately verified proxy/bridge design is implemented.
4. Cloudflare R2 is S3-compatible object storage suitable for immutable knowledge captures, assets, archive bundles, and generated extension packages. Keep buckets private and expose operations only through authenticated application services.
5. Cloudflare Queues provides asynchronous producer/consumer processing. It is suitable for decoupling ingestion, parsing/OCR, embedding, archive export, and package build jobs.
6. OpenAI's current developer path is MCP-based plugins/apps, with Apps SDK for app experiences and optional UI. A custom MCP server must expose a publicly reachable HTTPS endpoint (or supported secure tunnel) and be explicitly connected/tested in ChatGPT. Source-code generation, deployment, connection, and workspace publication are separate lifecycle stages.

## 2. Evidence reviewed — Cloudflare

### React frontend
- React + Vite on Workers: https://developers.cloudflare.com/workers/framework-guides/web-apps/react/
- Static Assets: https://developers.cloudflare.com/workers/static-assets/
- Cloudflare's React guide supports a React SPA with a Worker API and Git-connected deployment. New projects should use this current Workers path.
- Pages remains documented and existing Pages projects can continue to be used, but the current Pages landing/get-started documentation directs new static and full-stack applications toward Workers. Do not select Pages as the default for a new build without a specific reason.

### FastAPI / Python runtime
- Containers overview: https://developers.cloudflare.com/containers/
- Containers getting started: https://developers.cloudflare.com/containers/get-started/
- Container deployment: https://developers.cloudflare.com/containers/guides/deploy/
- Container limits: https://developers.cloudflare.com/containers/platform/limits/
- Containers are available on Workers Paid and support applications built for different runtimes. Instance types have defined CPU, memory, and disk limits; initial design must size the container based on measured workload.
- Proposed role: run the conventional FastAPI application in a container, fronted/routed by a Cloudflare Worker. Keep the Worker responsible for edge routing, static assets, and Cloudflare-native bindings; keep business APIs and Python libraries in FastAPI.

### PostgreSQL
- Hyperdrive overview: https://developers.cloudflare.com/hyperdrive/
- PostgreSQL connection guide: https://developers.cloudflare.com/hyperdrive/examples/connect-to-postgres/
- Connection pooling: https://developers.cloudflare.com/hyperdrive/concepts/connection-pooling/
- Hyperdrive supports existing PostgreSQL providers including Supabase and Neon, and pools connections for Workers.
- Important boundary: Hyperdrive is documented as a Worker-to-database integration. The FastAPI Container must not be configured as if it can directly access a Worker binding. Start with managed PostgreSQL + TLS + SQLAlchemy/asyncpg connection pooling from FastAPI. Revisit a Worker-mediated database design only if it is justified and tested.

### R2 object storage
- R2 overview: https://developers.cloudflare.com/r2/how-r2-works/
- R2 Workers API: https://developers.cloudflare.com/r2/get-started/workers-api/
- R2 is S3-compatible, strongly consistent, and has no egress fees according to Cloudflare's documentation.
- Proposed use: raw source captures where legally permitted, normalized HTML/Markdown, local assets, PDF renditions, archive manifests, checksums, and generated ZIP artifacts.
- Security: private bucket by default; use server-side authorization, scoped credentials, and short-lived access where needed. Never put R2 credentials in the React client.

### Background jobs
- Queues getting started: https://developers.cloudflare.com/queues/get-started/
- Queue concepts: https://developers.cloudflare.com/queues/reference/how-queues-works/
- Queues supports producer/consumer processing and decouples asynchronous work. Delivery ordering is not guaranteed; consumers must be idempotent and use job IDs/state transitions.

## 3. Evidence reviewed — OpenAI / ChatGPT

- Apps SDK: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- Custom MCP servers in ChatGPT: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt
- MCP server and UI quickstart: https://developers.openai.com/plugins/build/app-quickstart
- MCP Extensions: https://developers.openai.com/plugins/build/extensions
- Official MCP extensions repository: https://github.com/openai/mcp-extensions
- OpenAI docs describe Apps SDK as built on MCP, with optional UI. A custom MCP server exposes tools; an MCP app may additionally expose an interactive interface.
- ChatGPT custom server connection requires a reachable HTTPS MCP endpoint or supported secure tunnel, authentication configuration as applicable, tool scan, and testing. Workspace permissions and plan policies apply.
- Workspace publication is a separate admin-controlled action on supported workspace plans. Do not claim a generated package is installed or published automatically.
- MCP Extensions add ChatGPT-specific surfaces such as sidebar entrypoints, composer mentions, and file handlers. Treat these as an optional capability target with compatibility tests, not a prerequisite for a basic MCP server.

## 4. Recommended platform mapping for the project

| Capability | Initial target | Boundary / note |
|---|---|---|
| React + TypeScript UI | Cloudflare Workers Static Assets + Vite plugin | Preferred current path for a new React app |
| Edge routing / API gateway | Cloudflare Worker | Route /api and MCP traffic to services |
| Python API | FastAPI in Cloudflare Container | Conventional Python runtime; size and test instance |
| Canonical relational data | Managed PostgreSQL | External managed database; TLS and migrations |
| Worker-to-Postgres optimization | Hyperdrive | For Worker runtime only unless another path is separately verified |
| Knowledge objects / artifacts | Private Cloudflare R2 | S3-compatible object storage |
| Async processing | Cloudflare Queues + consumers | Idempotent jobs; ordering not guaranteed |
| MCP server | FastAPI-hosted MCP endpoint or dedicated MCP service | Public HTTPS endpoint, auth, tool scan, tests |
| Extension package output | R2 private artifact storage | Versioned ZIP/source bundle; package != install |
| Domain / TLS / DNS | Cloudflare | Custom domain and HTTPS routing |

## 5. Proposed request and job flow

1. Browser loads React assets from the Cloudflare Worker.
2. React calls same-origin /api endpoints handled by the Worker gateway.
3. Gateway forwards business API requests to the FastAPI Container.
4. FastAPI authenticates/authorizes the user and reads/writes PostgreSQL using TLS connection pooling.
5. FastAPI stores large files and generated artifacts in private R2 using S3-compatible access.
6. FastAPI submits asynchronous work through a controlled queue producer path; Workers/consumers process queue messages and update job state.
7. The MCP endpoint exposes only explicitly authorized capabilities and calls the same application service layer, not ad hoc database logic.
8. ChatGPT connects to the deployed HTTPS MCP endpoint; connection and installation are verified separately in ChatGPT.

## 6. Design constraints and risks

- Cloudflare Containers are a paid-plan capability; confirm account entitlement and resource limits before committing production sizing.
- PostgreSQL is not replaced by Hyperdrive. Hyperdrive is a connection-pooling/acceleration layer for Workers.
- Do not route all Python database traffic through Hyperdrive without a supported, tested bridge.
- Container lifecycle, cold starts, concurrency, disk persistence, and outbound networking require explicit tests. Do not use a container's local disk as durable knowledge storage.
- Queue delivery can be retried and is not ordered; use idempotency keys, retry limits, dead-letter handling, and durable job records in PostgreSQL.
- R2 bucket access must remain private and authorization must be enforced by the application.
- MCP tools that mutate user data need clear descriptions, least-privilege scopes, audit logging, and confirmation behavior appropriate to risk.
- Preserve source provenance, capture timestamp, license/rights status, content hash, and immutable archive versions.

## 7. Verification checklist for the next windows

- [ ] Confirm Cloudflare account plan permits Containers and the required instance type.
- [ ] Create a minimal FastAPI Container proof-of-concept and verify health/readiness endpoints.
- [ ] Verify Container-to-managed-PostgreSQL TLS connectivity, migrations, and pool behavior.
- [ ] Verify private R2 read/write using server-side credentials; test denied unauthenticated access.
- [ ] Verify queue publish/consume, retries, duplicate delivery, and idempotency.
- [ ] Build React + Vite and preview/deploy as Workers Static Assets.
- [ ] Verify Worker-to-FastAPI routing, timeouts, request size, and auth propagation.
- [ ] Implement MCP endpoint and run protocol/tool discovery tests.
- [ ] Connect the deployed MCP endpoint to ChatGPT and verify tool calls in the target account/workspace.
- [ ] Record deployment, connection, and installation evidence separately.

## 8. Handoff to other windows

- Window 02 — KNOWLEDGE READER: read this record, extract normalized source records, limitations, and terminology; do not modify implementation.
- Window 03 — SYSTEM ARCHITECTURE: use Sections 4–6 as evidence inputs; produce the definitive topology and trust boundaries.
- Window 04 — SOURCE CODE BUILDER: implement only after architecture decisions are frozen; keep Cloudflare-specific adapters isolated.
- Window 05 — DEPLOYMENT & VERIFICATION: use Section 7 as the acceptance checklist; report only observed outcomes.

## 9. Source publication dates / freshness
Cloudflare documentation pages reviewed on 2026-12-15 include updates dated Sep–Dec 2026 as shown on the respective pages. OpenAI Help Center Apps SDK and custom MCP server articles were marked updated two days before review. Recheck platform limits and ChatGPT workspace eligibility immediately before deployment because these are mutable product details.

## 10. Change log
- 2026-12-15: Created Research Window 01 as a new additive file. No prior research, architecture, or implementation documents were overwritten.
