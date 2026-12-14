# ChatGPT Extension Builder — Implementation Specification

- Specification ID: CHATGPT-EXT-BUILDER-001
- Status: Implementation specification; no application code or deployment is included in this document.
- Date: 2026-12-15
- Parent architecture: [AI Knowledge Management Web Application Architecture](ai-knowledge-web-app-architecture.md)
- Research catalog: [AI Knowledge Base Research Catalog](ai-km-research-catalog.md)

## 1. Product objective

Build a persistent full-stack web application that lets an owner design, generate, test, package, version and maintain integrations intended for ChatGPT.

The application is a builder and control plane. Generated projects are separate deployable runtimes. The builder must not confuse generating a package with deploying an MCP server, connecting it to a ChatGPT account/workspace, or publishing it in a directory.

## 2. Supported output targets

| Target | Generated artifact | Runtime behavior |
|---|---|---|
| MCP plugin / custom MCP server | MCP server, tool schemas, auth and deployment files | Exposes tools/resources to ChatGPT |
| ChatGPT App (Apps SDK) | MCP server plus optional app UI | Provides tools and optional interactive experience inside ChatGPT |
| MCP Apps UI | Portable UI resource and host-bridge integration | Renders in compatible MCP Apps hosts |
| OpenAI MCP Extensions | Optional extension modules and metadata | Integrates with supported ChatGPT surfaces |
| Custom GPT Action adapter | OpenAPI contract and action configuration material | Connects a GPT action to an external API; separate target from MCP Apps |

The product UI must label each target accurately. It must not call all targets “browser extensions”.

## 3. Initial technology baseline

- Frontend: React + TypeScript.
- Backend: Python + FastAPI, modular monolith.
- Primary database: PostgreSQL.
- Search: PostgreSQL full-text search; pgvector for semantic retrieval when enabled.
- File storage: S3-compatible private object storage.
- Background jobs: queue-backed workers for ingestion, builds and tests.
- Generated MCP server templates: TypeScript first; Python template as a separately versioned capability.
- Local archive output: self-contained HTML, Markdown, JSON and permitted source captures.
- Deployment: containerized services; environment-specific configuration and secret manager.

Technology choices are initial implementation defaults. Keep provider-specific implementations behind adapters.

## 4. Main application modules

1. Identity and Access — users, roles, sessions, workspace/project ownership.
2. Knowledge Library — source registry, documents, immutable versions, metadata, tags and evidence.
3. Offline Archive — export self-contained HTML packages, local search index, manifests and SHA-256 checksums.
4. Extension Projects — project registry, target type, version history and lifecycle.
5. Capability Designer — tool definitions, schemas, annotations, permissions and side-effect levels.
6. Template Registry — versioned server, UI, auth, tests and deployment templates.
7. Code Generator — deterministic generation from project definitions and pinned templates.
8. Build Orchestrator — isolated build jobs, artifact manifests and reproducibility.
9. Test Lab — MCP protocol tests, schema tests, UI tests, authorization tests and security checks.
10. Package Registry — immutable generated artifacts, hashes and release notes.
11. ChatGPT Connection Records — manual/custom-app setup state, endpoint, workspace/account reference and evidence.
12. Release Manager — versioning, deployment state, rollback and submission checklist.
13. Audit and Observability — actor, action, resource, correlation ID, job status and redacted telemetry.

Each module owns one capability and has an explicit API boundary.

## 5. Core user workflow

1. Create an extension project.
2. Select one output target.
3. Define the user outcome and required capabilities.
4. Add one tool per capability; define input/output JSON schemas and permissions.
5. Select server runtime and optional UI template.
6. Generate the project from a pinned template version.
7. Run build and static validation in an isolated worker.
8. Run MCP protocol, contract, authorization and security tests.
9. Review generated source and test report.
10. Create an immutable package with manifest and checksums.
11. Deploy the generated MCP server to a public HTTPS endpoint using a separate deployment operation.
12. Follow the ChatGPT custom app/plugin connection workflow and record evidence.
13. Run a post-connection smoke test and record observed status.
14. Create a release; retain prior versions and rollback references.

## 6. Initial API surface

### Knowledge
- POST /api/v1/sources
- POST /api/v1/documents
- GET /api/v1/documents/{document_id}
- POST /api/v1/documents/{document_id}/versions
- POST /api/v1/archive/exports
- GET /api/v1/archive/exports/{export_id}

### Extension projects
- POST /api/v1/extension-projects
- GET /api/v1/extension-projects
- GET /api/v1/extension-projects/{project_id}
- POST /api/v1/extension-projects/{project_id}/versions
- POST /api/v1/extension-projects/{project_id}/capabilities
- PUT /api/v1/extension-projects/{project_id}/capabilities/{capability_id}

### Build and test
- POST /api/v1/extension-projects/{project_id}/builds
- GET /api/v1/builds/{build_id}
- POST /api/v1/builds/{build_id}/tests
- GET /api/v1/test-runs/{test_run_id}
- GET /api/v1/builds/{build_id}/artifacts

### Release and connection tracking
- POST /api/v1/releases
- GET /api/v1/releases/{release_id}
- POST /api/v1/chatgpt-connections
- GET /api/v1/chatgpt-connections/{connection_id}
- POST /api/v1/chatgpt-connections/{connection_id}/verification

All write endpoints require authentication, authorization, validation, idempotency where applicable and audit events.

## 7. Minimum database entities

- users, roles, memberships
- sources, documents, document_versions, evidence, tags, record_tags
- archive_exports, archive_files, content_checksums
- extension_projects, project_versions, capability_definitions
- ui_resources, auth_profiles, template_versions
- build_runs, build_artifacts, test_runs, security_findings
- releases, chatgpt_connections, installation_verifications
- audit_events

Store large files and generated archives in object storage; store metadata, relationships, permissions and state in PostgreSQL.

## 8. Offline archive requirements

An exported archive must contain:
- index.html with navigation and local search
- one HTML document per knowledge record
- Markdown source rendition
- metadata.json and manifest.json
- permitted original source captures
- local assets only
- SHA-256 checksum manifest

The archive must open directly from local disk. It must not require remote fonts, CDN scripts, external stylesheets, API calls or a running web server for core reading and search.

## 9. Generated MCP project contract

A generated project must include:
- server entrypoint and /mcp endpoint
- explicit tool/resource/prompt registration
- schema definitions and handler implementations
- authentication and authorization integration points
- configuration loader and .env.example with placeholders only
- health/readiness route
- protocol, contract and security tests
- Dockerfile and deployment configuration
- README and ChatGPT connection instructions
- manifest with template version, source revision, capability list and artifact hash

Never generate real secrets or embed credentials in browser code.

## 10. Security and quality gates

A build cannot be marked validated until:
- all declared tool schemas pass validation;
- protocol initialization and tool discovery succeed;
- every tool call enforces authorization;
- read-only tools have no mutation side effects;
- write/destructive tools are accurately annotated and audited;
- untrusted retrieved content cannot grant tool permissions;
- UI origin and CSP policy are defined;
- SSRF controls are tested for URL-fetching tools;
- secrets are absent from source, artifacts and logs;
- dependency and template versions are recorded;
- test reports and artifact hashes are stored.

## 11. ChatGPT connection and installation semantics

The builder prepares and tests the MCP server and its package. ChatGPT connection is a separate operation performed through the ChatGPT account/workspace interface and available permissions.

The application may record:
- endpoint URL and deployment revision;
- target ChatGPT workspace/account reference;
- connection setup date;
- tool scan/discovery result;
- smoke-test evidence;
- current observed state.

The application must never infer “installed”, “connected”, “approved” or “published” from a successful build. Public directory submission and approval are separate release states.

## 12. Delivery phases

### Phase A — Foundation
Repository layout, FastAPI app, React app, PostgreSQL migrations, authentication boundary, health/readiness, CI tests and environment templates.

### Phase B — Knowledge and offline memory
Source/document registry, versioning, upload, parsing job, metadata, HTML archive exporter, offline search and checksum verification.

### Phase C — Extension Builder core
Project registry, capability designer, template registry, deterministic MCP server generation, build jobs and package registry.

### Phase D — Test Lab and UI
MCP protocol tests, security checks, optional MCP Apps UI template, host bridge and preview/test experience.

### Phase E — ChatGPT connection workflow
Deployment adapter, endpoint health, ChatGPT setup guide, connection records and evidence-based smoke-test tracking.

### Phase F — Training and evaluation
Separate dataset curation, RAG evaluation, training job orchestration and model registry. These must not be merged into the extension builder or treated as a side effect of document ingestion.

## 13. Definition of done for the first usable release

- A user can create a persistent knowledge record and retrieve it after restarting the application.
- A user can export and open an offline archive with the network disconnected.
- A user can create an MCP project with at least one tool.
- The builder generates a runnable MCP server from a pinned template.
- Automated tests validate tool discovery and invocation.
- A package can be downloaded with manifest and checksums.
- No secret is committed or emitted into frontend assets.
- ChatGPT connection instructions are generated and connection status is evidence-based.

## 14. Official technical references

- Apps SDK overview: https://help.openai.com/en/articles/12515353-building-with-the-apps-sdk
- MCP server and UI quickstart: https://developers.openai.com/plugins/build/app-quickstart
- MCP Extensions: https://developers.openai.com/plugins/build/extensions
- Connecting custom MCP servers: https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers
- Apps in ChatGPT: https://help.openai.com/en/articles/11487775-connectors-in-chatgpt
- Official Apps SDK examples: https://github.com/openai/openai-apps-sdk-examples
- FastAPI modular applications: https://fastapi.tiangolo.com/tutorial/bigger-applications/
- PostgreSQL documentation: https://www.postgresql.org/docs/
- pgvector: https://github.com/pgvector/pgvector

## 15. Change log

- 2026-12-15: Initial implementation specification created.
- Scope includes persistent knowledge/memory, offline archive, ChatGPT MCP/plugin/App builder, testing, packaging and connection tracking.
- This specification does not claim that the application, generated extension, deployment or ChatGPT installation already exists.
