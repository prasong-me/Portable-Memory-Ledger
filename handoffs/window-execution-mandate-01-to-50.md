# Additive Execution Mandate — Windows 01–50
Created: 2026-12-15
Status: ACTIVE WORKFLOW INSTRUCTION
Retention rule: All existing conversations, windows, documents, commits, and handoffs remain retained. This mandate adds a continuation target; it does not replace prior work.

## 1. Objective
Extend the multi-window workflow from the initial five work areas to a controlled sequence of up to 50 independent work windows (Window 01 through Window 50), or 50 numbered execution steps where a separate chat window is not technically available.

The overall goal remains delivery of the real Cloudflare-first AI Knowledge Archive and ChatGPT MCP Extension Generator, including source code, verification, deployment, and ChatGPT connection testing.

## 2. Non-closure and history rules
1. Never close, delete, overwrite, archive away, or discard an earlier conversation/window as part of this workflow.
2. Every new work unit receives a new sequential number and a new additive handoff/version record.
3. Keep prior source documents, commits, execution records, and handoffs intact.
4. Corrections are new records linked to the earlier record; do not erase the earlier record.
5. One window owns one primary capability and its deliverables. Cross-window dependencies are passed through explicit handoff packages.
6. Do not claim that a new ChatGPT window was opened automatically. If the UI requires the user to open it, provide the exact handoff text and source link.
7. Do not create 50 empty chats or split work artificially. Open/use the next numbered window only when a distinct work capability or a clean execution boundary is needed. The numbered plan still tracks all 50 work units.

## 3. Execution rules
- Continue sequentially from the latest completed window/step; do not restart completed work.
- Each work unit must have an objective, inputs, actions, deliverables, verification evidence, unresolved gaps, and next handoff.
- Research uses authoritative sources; reading normalizes and checks evidence; architecture freezes decisions; implementation creates real source code; verification tests actual behavior; deployment changes live infrastructure only when authorized and supported.
- Use Cloudflare as the primary platform direction. Current target mapping: React/Vite on Workers Static Assets; FastAPI on Cloudflare Containers; managed PostgreSQL; private R2; Queues; HTTPS MCP endpoint. Revalidate mutable platform limits before implementation/deployment.
- Do not claim code is running, deployed, connected, or installed unless observed evidence proves it.
- Complete each work unit before marking it COMPLETE. If blocked, record BLOCKED/INCONCLUSIVE plus exact gaps and continue with a safe independent task where possible.
- Preserve a durable GitHub record for each material work unit and read it back after writing.

## 4. Fifty-window execution register

| Window | Primary capability | Required output |
|---|---|---|
| 01 | Cloudflare/OpenAI/MCP research | Official-source research record (completed; retained) |
| 02 | Knowledge reading and evidence normalization | Source register; verified/inferred/unresolved claim ledger |
| 03 | System architecture | C4/context/container/component diagrams; trust boundaries; ADRs |
| 04 | Requirements and acceptance criteria | Product requirements, user stories, definition of done |
| 05 | Repository and delivery governance | Branching, versioning, CI conventions, additive change policy |
| 06 | Cloudflare account/platform readiness | Account capability and plan evidence; limits register |
| 07 | Runtime proof of concept | FastAPI Container health/readiness proof |
| 08 | PostgreSQL proof of concept | TLS connectivity, migrations, pooling, backup/restore test |
| 09 | R2 proof of concept | Private bucket, object lifecycle, signed access test |
| 10 | Queues proof of concept | Producer/consumer, retry, dead-letter, idempotency test |
| 11 | React frontend foundation | React/Vite/TypeScript app and build verification |
| 12 | Worker gateway foundation | Static assets, routing, API proxy, environment separation |
| 13 | FastAPI project foundation | Modular app, settings, lifespan, health endpoints |
| 14 | Database schema and migrations | Initial PostgreSQL schema and migration tests |
| 15 | Identity and access control | Authentication, sessions/tokens, authorization policy |
| 16 | Audit and security baseline | Audit events, secret handling, threat model |
| 17 | Knowledge domain API | Knowledge records CRUD and API tests |
| 18 | File upload and object storage | Secure upload/download and R2 integration tests |
| 19 | Source capture and provenance | Capture metadata, rights status, immutable versions |
| 20 | Document parsing pipeline | HTML/Markdown/PDF parsing and extraction tests |
| 21 | OCR and asset extraction | OCR adapter, asset manifest, quality/error reporting |
| 22 | Normalization and deduplication | Canonicalization, hashes, duplicate detection |
| 23 | Chunking and metadata model | Stable chunk IDs, source lineage, version mapping |
| 24 | Embeddings and vector retrieval | Embedding adapter, pgvector indexing and tests |
| 25 | Full-text and hybrid search | PostgreSQL FTS + vector/hybrid retrieval evaluation |
| 26 | RAG orchestration | Retrieval, context assembly, citations, abstention |
| 27 | Knowledge review UI | Review queue, provenance display, approval workflow |
| 28 | Offline archive exporter | Self-contained HTML/Markdown/JSON archive bundle |
| 29 | Offline archive verifier | Hash manifest, offline-open and integrity tests |
| 30 | MCP server foundation | MCP endpoint, discovery, schema and protocol tests |
| 31 | Capability designer | Tool definitions, input/output schemas, validation |
| 32 | MCP extension generator | Reproducible project scaffolding and package generation |
| 33 | MCP Apps UI support | Optional UI resources and compatibility tests |
| 34 | Authentication and consent for MCP | Least privilege, OAuth/auth config, consent boundaries |
| 35 | Extension security review | Prompt injection, SSRF, data leakage, side-effect review |
| 36 | Extension test lab | Local/CI protocol tests, fixtures, regression suite |
| 37 | Package registry and versioning | Immutable artifacts, manifests, checksums |
| 38 | ChatGPT connection workflow | Instructions and evidence for custom MCP connection |
| 39 | Dataset curation | Dataset lineage, rights, filtering, split management |
| 40 | Training/adaptation workflow | Separate fine-tuning/PEFT orchestration design and code boundaries |
| 41 | Evaluation framework | Retrieval, generation, safety, regression evaluations |
| 42 | Observability | Logs, metrics, traces, dashboards, alerts |
| 43 | CI quality gates | Lint, typecheck, tests, security and build pipeline |
| 44 | Staging deployment | Deploy staging environment and verify all services |
| 45 | Production deployment | Production rollout, DNS/TLS, secrets and rollback |
| 46 | End-to-end integration tests | Browser-to-API-to-DB/R2/Queue/MCP test evidence |
| 47 | ChatGPT installation/connection verification | Verify target workspace/account connection and tool invocation |
| 48 | Backup, recovery and resilience | Restore drill, retention, failure-mode tests |
| 49 | Documentation and operator runbooks | User/admin docs, troubleshooting, operational handover |
| 50 | Final acceptance and release | Full acceptance report, known gaps, release record, retained history index |

## 5. Current execution position
- Window 01: COMPLETE. Research record exists at knowledge/research-window-01-cloudflare-openai-mcp-2026-12-15.md.
- Window 01 → Window 02 handoff: COMPLETE. Handoff exists at handoffs/handoff-window-01-to-window-02-2026-12-15.md.
- Next work unit: Window 02 — Knowledge Reader and Evidence Normalization.
- Windows 03–50: PLANNED, NOT EXECUTED.
- The original five-window work split is preserved as the initial capability grouping; this 50-window register refines it into independently verifiable work units.

## 6. Mandatory handoff package format
Each completed window must produce a new handoff file containing:
- window number and title
- status and completion date
- source links and exact commit/file references
- observed evidence and verification method
- deliverables created
- unresolved gaps and risks
- precise task for the next window
- explicit statement that previous windows and versions remain retained

## 7. Next-window start instruction
Window 02 must read the existing Window 01 research record and the Window 01→02 handoff, then execute the Window 02 deliverables. It must not start implementation or deployment. On completion, it must create and verify a new handoff for Window 03.

## 8. Change log
- 2026-12-15: Added 50-window execution target and retention rules. No prior file or record was modified or removed.
