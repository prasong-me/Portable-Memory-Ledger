# IRIS Project Execution Route — 50 Windows
Date: 2026-12-15
Route version: 1.0
Status: ACTIVE ROUTE
Repository: prasong-me/Portable-Memory-Ledger

## 1. Route directive

Execute the AI Knowledge Archive and ChatGPT MCP Extension Generator project through Window 50 in sequential, independently scoped work windows.

**Never close, delete, overwrite, merge, or discard an earlier window.** Every new work unit gets a new window number and a new additive record/package. Window 01 is completed and retained. Window 02 is the next active work window. Continue sequentially through Window 50.

A window means a separate ChatGPT conversation/workspace manually opened by the user. The assistant must not claim it can open, close, or manage ChatGPT windows itself. For each transition, generate a ready-to-copy handoff package and the exact launch instruction for the next window.

## 2. Global execution rules

1. Work strictly in ascending order: 01 → 02 → ... → 50.
2. One window = one primary capability and one bounded deliverable.
3. Research searches; Reader reads and validates; Architecture designs; Builder codes; QA tests; Deployment deploys. Do not mix roles.
4. Do not skip a window. If blocked, mark it BLOCKED with evidence and gaps, create a recovery task within the same window, and continue only when its exit criteria are met.
5. Do not claim an operation is complete without observable evidence.
6. Every window creates a new versioned/additive artifact or a signed-off evidence record. Preserve all prior files and commits.
7. Never update/delete old route artifacts to make the new work fit. Corrections must be new files linked to the prior artifact.
8. Use Cloudflare as the primary platform direction. External managed PostgreSQL is allowed as the canonical database; it does not change Cloudflare-first hosting.
9. Keep production secrets out of source control. Use placeholders and secret managers.
10. Separate source generation, build, deployment, ChatGPT connection, workspace installation, and publication as different acceptance gates.
11. Use primary vendor documentation for mutable platform facts and re-check immediately before implementation/deployment.
12. At each window completion: create output, verify by reading it back, record commit and file SHA, list unresolved gaps, and create the next handoff.
13. Never ask routine confirmation questions. Ask only when a required credential, authorization, or irreversible decision is genuinely missing.
14. Do not claim that a new ChatGPT conversation has been opened. Provide the next launch instruction for the user to open it.
15. Each window's handoff must link to all required prior inputs and state the exact next window number.

## 3. Project destination

Deliver a working, secure, auditable full-stack AI Knowledge Archive and ChatGPT MCP Extension Generator.

Target platform:
- Frontend: React + TypeScript + Vite on Cloudflare Workers Static Assets.
- Edge: Cloudflare Workers for routing, static delivery, and Cloudflare-native bindings.
- Python API: FastAPI on Cloudflare Containers, subject to current account and runtime limits.
- Canonical relational database: managed PostgreSQL with TLS, migrations, backups, and application connection pooling.
- Object archive and build artifacts: private Cloudflare R2.
- Async work: Cloudflare Queues and idempotent consumers.
- Retrieval: PostgreSQL full-text search + pgvector initially; pluggable retrieval/reranking adapters.
- MCP: authenticated HTTPS MCP server with least-privilege tools and auditable operations.
- ChatGPT integration: Apps SDK/MCP-compatible integration, with optional UI and MCP Extensions where supported.
- Offline archive: self-contained HTML/Markdown/JSON/assets with provenance, checksums, and no runtime CDN dependency.

Important boundary: Hyperdrive is a Workers database connection optimization. Do not assume a FastAPI Container can directly consume a Workers Hyperdrive binding. Prove any alternative path before adopting it.

## 4. Window sequence and exit criteria

### Phase A — Research and source validation

**Window 01 — RESEARCH: Cloudflare + OpenAI MCP (COMPLETE)**
- Input/output: knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md
- Exit: official-source research committed and read-back verified.
- Retained handoff: handoffs/handoff-window-01-to-window-02-2026-12-15.md

**Window 02 — KNOWLEDGE READER: Normalize and validate sources**
- Read Window 01; create source register, separate documented facts from inferences, mark unknowns NOT OBSERVED, flag stale/mutable claims.
- Exit: source register and evidence-quality report committed/read-back verified; handoff to Window 03.

**Window 03 — RESEARCH: OpenAI Apps SDK / MCP / Extensions deep dive**
- Validate current protocol, app lifecycle, authentication, tool annotations, UI resources, extension surfaces, account/workspace constraints.
- Exit: source-backed compatibility matrix; handoff to Window 04.

**Window 04 — RESEARCH: Cloudflare runtime and platform limits**
- Validate Workers, Containers, R2, Queues, networking, custom domains, observability, plan requirements and current limits.
- Exit: platform capability/limit matrix; handoff to Window 05.

**Window 05 — RESEARCH: Security, privacy, licensing and archive integrity**
- Validate OWASP LLM guidance, NIST AI RMF, data rights, retention, encryption, secrets, prompt injection, SSRF, provenance and offline archive.
- Exit: control/source register; handoff to Window 06.

### Phase B — Knowledge processing and product requirements

**Window 06 — READER: Consolidated source library**
- Deduplicate and classify research sources; retain provenance and freshness.
- Exit: canonical source catalog v2; handoff to Window 07.

**Window 07 — READER: Requirements extraction**
- Extract functional/nonfunctional requirements from retained architecture/specification files.
- Exit: traceable requirements register; handoff to Window 08.

**Window 08 — READER: Data and content policy**
- Define source capture rights, permitted storage, restricted content handling, retention and deletion policy.
- Exit: data policy record; handoff to Window 09.

**Window 09 — READER: User workflows**
- Map knowledge capture, review, search, retrieval, extension authoring, testing and release workflows.
- Exit: user workflow specification; handoff to Window 10.

**Window 10 — PRODUCT: Acceptance and release scope**
- Define MVP boundary, measurable acceptance tests, non-goals and release gates.
- Exit: MVP acceptance specification; handoff to Window 11.

### Phase C — Architecture and technical design

**Window 11 — ARCHITECTURE: System context**
- Define actors, trust boundaries, system context and external dependencies.
- Exit: context diagram and decision record; handoff to Window 12.

**Window 12 — ARCHITECTURE: Cloudflare deployment topology**
- Design Workers gateway, Static Assets, Containers, R2, Queues, managed PostgreSQL and network paths.
- Exit: deployment topology and verified platform decisions; handoff to Window 13.

**Window 13 — ARCHITECTURE: Backend service boundaries**
- Define FastAPI modules, service interfaces, async job lifecycle, MCP adapter boundary.
- Exit: backend component design; handoff to Window 14.

**Window 14 — ARCHITECTURE: Database and object model**
- Define PostgreSQL schema, indexes, vector strategy, R2 object layout, versioning and migrations.
- Exit: ERD/schema specification; handoff to Window 15.

**Window 15 — ARCHITECTURE: Security and operations**
- Define identity, RBAC, secrets, audit, backup, restore, observability, threat model and incident handling.
- Exit: security/operations architecture sign-off; handoff to Window 16.

### Phase D — Source code foundation

**Window 16 — BUILDER: Repository and monorepo foundation**
- Create additive source tree, tooling, linting, type checking, test conventions and contribution guide.
- Exit: repository structure builds; handoff to Window 17.

**Window 17 — BUILDER: FastAPI application skeleton**
- Implement app factory, settings, health/readiness, versioning, error handling and OpenAPI.
- Exit: API starts and tests pass; handoff to Window 18.

**Window 18 — BUILDER: PostgreSQL integration**
- Implement SQLAlchemy/asyncpg connection management, migrations, transaction policy and health probe.
- Exit: integration tests against PostgreSQL pass; handoff to Window 19.

**Window 19 — BUILDER: Identity and access control**
- Implement authentication integration points, users, roles, sessions/tokens and authorization dependencies.
- Exit: access-control tests pass; handoff to Window 20.

**Window 20 — BUILDER: Audit and configuration**
- Implement structured logs, audit events, safe configuration, secret placeholders and correlation IDs.
- Exit: audit/config tests pass; handoff to Window 21.

### Phase E — Knowledge archive implementation

**Window 21 — BUILDER: Knowledge domain model**
- Implement source, document, version, capture, rights, review and provenance entities.
- Exit: domain/API tests pass; handoff to Window 22.

**Window 22 — BUILDER: Ingestion API**
- Implement authenticated ingestion endpoints and job creation.
- Exit: ingestion API integration tests pass; handoff to Window 23.

**Window 23 — BUILDER: R2 storage adapter**
- Implement private bucket access, object metadata, checksums, version-safe writes and signed access where needed.
- Exit: R2 integration and authorization tests pass; handoff to Window 24.

**Window 24 — BUILDER: Parsing and normalization workers**
- Implement HTML/Markdown/PDF parsing, metadata normalization and restricted-content handling.
- Exit: fixture-based parser tests pass; handoff to Window 25.

**Window 25 — BUILDER: Offline archive exporter**
- Generate self-contained HTML/Markdown/JSON/assets archive with local search index and SHA-256 manifest.
- Exit: archive opens offline and integrity checks pass; handoff to Window 26.

### Phase F — Retrieval and knowledge experience

**Window 26 — BUILDER: Chunking and embedding pipeline**
- Implement deterministic chunking, embedding provider adapter, retries and index versioning.
- Exit: reproducible indexing tests pass; handoff to Window 27.

**Window 27 — BUILDER: Search and retrieval**
- Implement PostgreSQL full-text + pgvector hybrid retrieval and citation/provenance output.
- Exit: retrieval evaluation fixtures pass; handoff to Window 28.

**Window 28 — BUILDER: RAG service**
- Implement context assembly, source citations, policy filters and provider adapter boundary.
- Exit: grounded-answer tests pass; handoff to Window 29.

**Window 29 — BUILDER: React knowledge UI**
- Implement document list/detail, capture/review, metadata, provenance and archive status screens.
- Exit: frontend tests and API integration pass; handoff to Window 30.

**Window 30 — BUILDER: Knowledge administration**
- Implement taxonomy, tags, collections, deduplication review, version history and export controls.
- Exit: end-to-end knowledge workflow passes; handoff to Window 31.

### Phase G — MCP Extension Generator

**Window 31 — BUILDER: Extension project domain**
- Implement extension projects, immutable versions, capabilities, auth profiles, build/test/release records.
- Exit: domain and API tests pass; handoff to Window 32.

**Window 32 — BUILDER: Capability designer**
- Implement tool definitions, JSON Schema validation, annotations, scopes and risk classification.
- Exit: schema validation and permission tests pass; handoff to Window 33.

**Window 33 — BUILDER: MCP server templates**
- Generate maintainable MCP server source templates with isolated business-service adapters.
- Exit: generated sample server builds and starts; handoff to Window 34.

**Window 34 — BUILDER: MCP UI resources**
- Implement optional Apps SDK/MCP UI resource templates and compatibility metadata.
- Exit: UI resource fixtures validate; handoff to Window 35.

**Window 35 — BUILDER: Extension package builder**
- Generate versioned ZIP/source artifacts, manifests, checksums, SBOM/dependency metadata and package provenance.
- Exit: package reproducibility and integrity tests pass; handoff to Window 36.

### Phase H — Test lab and quality

**Window 36 — QA: MCP protocol and tool tests**
- Test initialize, discovery, schemas, tool calls, errors, auth, timeouts and side-effect controls.
- Exit: protocol conformance report; handoff to Window 37.

**Window 37 — QA: Security testing**
- Test auth bypass, tenant isolation, SSRF, prompt injection boundaries, secret leakage, unsafe file access and rate limits.
- Exit: security findings triaged; no unresolved critical/high findings for release; handoff to Window 38.

**Window 38 — QA: Backend and database performance**
- Test load, connection pools, indexes, migrations, transaction behavior and recovery.
- Exit: benchmark and capacity report; handoff to Window 39.

**Window 39 — QA: Frontend accessibility and usability**
- Test responsive layouts, keyboard navigation, accessibility, loading/error states and usability flows.
- Exit: UI QA report; handoff to Window 40.

**Window 40 — QA: End-to-end regression**
- Test complete capture → archive → retrieval → extension build → package workflow.
- Exit: automated regression suite passes; handoff to Window 41.

### Phase I — Cloudflare deployment preparation and rollout

**Window 41 — DEPLOY: Cloudflare account and project readiness**
- Verify account entitlements, Workers/Containers limits, R2, Queues, domains, billing and environment separation.
- Exit: account readiness evidence; handoff to Window 42.

**Window 42 — DEPLOY: Infrastructure configuration**
- Create versioned Cloudflare configuration, bindings, routing, private buckets, queues and secrets references.
- Exit: infrastructure config validated; handoff to Window 43.

**Window 43 — DEPLOY: Managed PostgreSQL provisioning**
- Provision/select managed PostgreSQL, TLS, backups, migrations, least-privilege credentials and restore test.
- Exit: database readiness evidence; handoff to Window 44.

**Window 44 — DEPLOY: FastAPI Container**
- Build, deploy and health-check FastAPI Container; verify Worker routing and database connectivity.
- Exit: deployed API evidence and smoke tests; handoff to Window 45.

**Window 45 — DEPLOY: React Workers Static Assets**
- Build and deploy frontend; configure custom domain, HTTPS and same-origin API routing.
- Exit: live UI and route smoke tests; handoff to Window 46.

**Window 46 — DEPLOY: R2 and Queues production validation**
- Verify private object storage, queue retries, dead-letter handling, idempotency, audit and monitoring.
- Exit: production integration tests; handoff to Window 47.

### Phase J — ChatGPT integration and final release

**Window 47 — INTEGRATION: Public MCP endpoint**
- Deploy authenticated HTTPS MCP endpoint, configure scopes and run external protocol/tool discovery tests.
- Exit: endpoint reachability and MCP test evidence; handoff to Window 48.

**Window 48 — INTEGRATION: ChatGPT connection**
- Connect the MCP server in the authorized ChatGPT account/workspace; verify tool discovery and real tool calls.
- Exit: connection evidence; distinguish connected from installed/published; handoff to Window 49.

**Window 49 — RELEASE: Extension validation and workspace rollout**
- Validate optional Apps SDK UI/MCP Extensions, workspace policies, admin approval, rollout and rollback.
- Exit: installation/rollout evidence or explicit account-policy blocker; handoff to Window 50.

**Window 50 — FINAL: System acceptance and operations handover**
- Run full acceptance suite, backup/restore drill, security review, release manifest, runbooks, architecture/source links and known-issues register.
- Exit: signed-off delivery pack with live endpoints, version/commit identifiers, deployment evidence, ChatGPT connection/install state, operations owner actions and rollback instructions. If any gate is not met, report BLOCKED/INCONCLUSIVE with evidence; never claim completion prematurely.

## 5. Current route cursor

- Window 01: COMPLETE — research record and handoff committed and verified.
- Window 02: NEXT — Knowledge Reader.
- Windows 03–50: NOT STARTED.
- Current route state: Window 01 outputs retained; Window 02 launch package prepared.

## 6. Handoff protocol

Every window must create:
1. window-NN-role-topic.md — output/evidence record.
2. handoffs/handoff-window-NN-to-window-NN+1-date.md — next-window task package.
3. Exact copy-ready launch instruction naming the next window and linking its handoff.
4. Read-back verification with commit SHA, file SHA, content checks, and observed status.

Window 50 does not hand off to another window; it produces the final operational handover while preserving all earlier windows.

## 7. Window 02 launch instruction

Copy the following into a newly opened ChatGPT conversation. Keep this conversation/window open as the route controller.

> Start WINDOW 02 — KNOWLEDGE READER. Read and execute the handoff package:
> https://github.com/prasong-me/Portable-Memory-Ledger/blob/main/handoffs/handoff-window-01-to-window-02-2026-12-15.md
> Read the Window 01 research record. Normalize every primary source into a source register; separate official documented facts from engineering inference; flag mutable details and NOT OBSERVED gaps. Create a new additive output file in GitHub, read it back, verify commit and file SHA, then create the handoff package and launch instruction for WINDOW 03. Do not modify or delete prior files. Do not start implementation or deployment.

## 8. Route change log

- 2026-12-15: Created 50-window execution route as a new additive artifact. Window 01 remains complete and unchanged. Window 02 is next. No earlier project artifacts were deleted or overwritten.


## 9. Additive execution record — Window 02 (2026-12-15)

This section is appended as a new route record. Sections 1–8 above are retained verbatim; no prior route content is removed or rewritten.

- Window 01: COMPLETE — retained; no changes.
- Window 02: COMPLETE — source reading, normalization, evidence classification, gap register, read-back verification, and Window 03 handoff completed.
- Windows 03–50: NOT STARTED.
- Current route cursor: WINDOW 03.

### Window 02 accepted outputs
1. Reader report: [knowledge/reader-window-02-source-register-evidence-quality-2026-12-15.md](../knowledge/reader-window-02-source-register-evidence-quality-2026-12-15.md)
   - Commit: `eda74df1fad43fe980892ced3cc9809cca5fa52f`
   - Blob SHA: `573794b8db13ce13c6f4748039c83de15815d1ef`
   - 18 source URLs normalized; 15 documented fact claims; 10 engineering inferences; 12 NOT OBSERVED gaps.
2. Handoff: [handoffs/handoff-window-02-to-window-03-2026-12-15.md](../handoffs/handoff-window-02-to-window-03-2026-12-15.md)
   - Commit: `1fb6b528f78fee84cc101c392672c1e919fb176d`
   - Blob SHA: `108302680a5df4e229869fa11cba3df719685309`

### Retention and correction record
- The original Window 01 research, Window 01→02 handoff, architecture document, implementation specification, original route content, and parallel-analysis addendum remain retained.
- The two Window 02 artifacts remain retained as evidence attachments, but the parent route above is the controlling execution record.
- Correction: the earlier execution report stated Window 02 was complete but failed to update this controlling route. This appended record repairs that control-state omission without removing the earlier record or any artifact.
- No code implementation, infrastructure provisioning, or deployment was performed in Window 02.

### Next controlled action
Start WINDOW 03 — RESEARCH: OpenAI Apps SDK / MCP / Extensions deep dive, using the Window 02→03 handoff. Do not skip Window 03 or begin implementation before the route's research, requirements, and architecture gates are satisfied.


## 10. Additive acceptance-policy correction — visible working-window requirement (2026-12-15)

This section is an additive correction. Sections 1–9 and all prior records remain retained verbatim.

### User acceptance rule
A window is NOT COMPLETE merely because a report, source register, plan, handoff, or other document was created.

Each window must contain real work within its assigned scope and a directly inspectable result in the corresponding work window. Acceptable evidence depends on the task and may include:
- a running application screen or interactive UI with the relevant workflow exercised;
- executable source code plus build/test output;
- a live API or service with successful request/response and health checks;
- an actual data ingestion, transformation, retrieval, or package operation with observable output;
- a real integration test or account-side operation with verifiable evidence.

Documents may preserve decisions and evidence, but are supporting records only and never substitute for the working deliverable.

### Window acceptance gate
A window may be marked COMPLETE only when all are true:
1. The correct window/work package is identifiable and remains accessible.
2. Scope-specific implementation or operation was actually performed.
3. The user-visible result is displayed in that window or a directly linked live preview/runtime.
4. The relevant workflow was exercised, not merely described.
5. Verification output is captured (test result, API response, runtime status, or equivalent).
6. The controlling route is updated additively with exact evidence and links.
7. The next window can consume the actual working output, not only a handoff document.

If any condition is missing, status must be BLOCKED, INCONCLUSIVE, or WORK IN PROGRESS; do not count it in execution completion.

### Reclassification under the new acceptance gate
- Window 01: RESEARCH ARTIFACTS PRESENT; NOT ACCEPTED AS A COMPLETE WORKING WINDOW under this newly clarified gate. Its research record remains retained.
- Window 02: SOURCE REVIEW ARTIFACTS PRESENT; NOT ACCEPTED AS A COMPLETE WORKING WINDOW under this newly clarified gate. Its report and handoff remain retained.
- Windows 03–50: NOT STARTED under the new acceptance gate.
- The historical completion claims in Sections 5, 8, and 9 remain preserved as historical records; this section is the current operational acceptance rule and does not erase those claims.

### Operational control
- Do not create document-only windows.
- Do not mark a window complete based on a commit alone.
- Keep all existing files, commits, reports, and handoffs.
- Continue the 50-window route as one cumulative execution history.
- A window's actual work output must be shown in the relevant window before advancing the acceptance cursor.
- Where the required Cloudflare/account/runtime capability is unavailable, record the exact blocker and continue with independent, in-scope work that does not misrepresent the blocked result.


## 11. Window 01 execution restart — live workbench deployed (2026-12-15)

This is an additive execution record. All preceding sections, files, and commits remain retained.

### Actual runtime deliverable
- Workbench: https://iris-50-window-workbench-zv1mcx.v2.appdeploy.ai/
- App ID: `iris-50-window-workbench-zv1mcx`
- Deployment status observed: `ready`
- Snapshot version: `1797284651896`
- Backend health endpoint: https://api-v2.appdeploy.ai/app/iris-50-window-workbench-zv1mcx/api/health
- Observed health response: `{"status":"ok","service":"iris-50-window-workbench"}`
- Browser inspection observed the deployed page title, all 50 distinct window entries, W01 execution panel, append-work form, history panel, and acceptance gate.
- AppDeploy QA snapshot: frontend_errors=[], network_errors=[], backend_errors=[].

### Actual capability delivered
- React/Vite user-visible 50-window execution board.
- Backend API for window inventory, append-only work records, and evidence-based acceptance.
- Persistent AppDeploy database-backed work and window records.
- Window completion is gated on a recorded result and verification evidence.
- UI labels document-only outputs as insufficient for completion.

### Current acceptance status
- Window 01: WORK IN PROGRESS — runtime deployed and frontend/backend health verified, but the evidence entry has not yet been appended through the visible UI form; therefore not accepted.
- Windows 02–50: NOT STARTED under the live-work acceptance gate.
- Accepted windows: 0/50.

### External interaction blocker
The browser automation wallet returned insufficient funds before a browser session started. No form submission was attempted and no work-log entry is claimed. The deployed UI remains available for the next execution action.

