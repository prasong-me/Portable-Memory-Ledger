# AI Knowledge Management Web Application — Architecture Reference

- Architecture ID: AI-WA-ARCH-001
- Status: Research-backed target architecture proposal; not implemented or deployed.
- Checked: 2026-12-15
- Linked catalog: [AI Knowledge Base Research Catalog](ai-km-research-catalog.md)
- Related existing reference: [OpenAI / ChatGPT Runtime Knowledge Base](openai-chatgpt-runtime-knowledge-base.md)

## 1. Goals and principles

Build a real modular web application with persistent storage, APIs, background processing, authentication, auditability and independently managed AI capabilities—not a static HTML page.

Principles:
- Canonical knowledge is provider-independent and source-attributed.
- Model inference is replaceable through provider adapters.
- Retrieval and model training are separate pipelines and lifecycle domains.
- Embeddings, chunks, summaries and indexes are derived artifacts rebuildable from canonical sources.
- Writes are permission-checked, versioned, attributable and auditable.
- Long-running ingestion, indexing, evaluation and training run asynchronously.
- Model output does not become authoritative knowledge without review and provenance.

## 2. Logical architecture

```mermaid
flowchart TD
  USER[User / Curator / Admin] --> WEB[React TypeScript Frontend]
  WEB --> API[FastAPI Backend]
  API --> IAM[Identity and Authorization]
  API --> KNOW[Knowledge Domain Service]
  KNOW --> SQL[(PostgreSQL Canonical Store)]
  KNOW --> OBJ[(Object Storage)]
  KNOW --> QUEUE[Job Queue]
  QUEUE --> INGEST[Ingestion Workers]
  INGEST --> PARSE[Parsing / OCR / Normalize]
  PARSE --> REVIEW[Validation and Human Review]
  REVIEW --> SQL
  REVIEW --> INDEX[Chunk / Embed / Index]
  INDEX --> VEC[(Vector + Full Text Search)]
  INDEX --> GRAPH[(Optional Knowledge Graph)]
  API --> RET[Retrieval Service]
  RET --> VEC
  RET --> GRAPH
  RET --> MODEL[Model Provider Adapter]
  MODEL --> OPENAI[OpenAI API]
  MODEL --> LOCAL[Self-hosted Model]
  API --> DATA[Training Dataset Service]
  DATA --> STORE[(Versioned Dataset Store)]
  STORE --> TRAIN[Training Workers]
  TRAIN --> EVAL[Evaluation Pipeline]
  EVAL --> REG[Model / Adapter Registry]
  REG --> MODEL
  API --> OBS[Audit and Telemetry]
  INGEST --> OBS
  TRAIN --> OBS
```

## 3. Application layers

### 3.1 Frontend
Candidate: React + TypeScript; final framework and hosting require requirements review.

Views:
- Dashboard: ingestion, index, evaluation and system health.
- Knowledge Library: sources, documents, versions, tags, categories and provenance.
- Source Detail: original URL/file, extracted text, metadata, rights and review state.
- Search & Ask: keyword/vector/hybrid search with citations and evidence inspection.
- Knowledge Graph: entities, relationships, claims and source links (optional phase).
- Dataset Studio: approved records, examples, transformations and train/validation/test splits.
- Training Lab: experiment config, compute budget, job status, checkpoints and metrics.
- Evaluation Lab: retrieval metrics, groundedness, regression and human review.
- Model Registry: base model, adapter/checkpoint, version, license, evaluation and deployment state.
- Administration: users, roles, policies, connectors and audit history.

Frontend handles presentation, client validation, accessibility, state and API interaction. Never expose provider secrets or privileged credentials in browser code.

### 3.2 FastAPI backend
Use modular routers and domain services. Proposed independent modules:
- auth: identity, sessions/tokens, roles and permissions.
- users: profiles and memberships.
- sources: source registry, URL/file metadata, licensing and provenance.
- documents: document versions, parsing state and extracted content.
- ingestion: job creation, queue dispatch, retry and idempotency.
- knowledge: concepts, claims, tags, collections and relationships.
- indexing: chunking, embedding, index lifecycle and versioning.
- retrieval: lexical/vector/hybrid search, filters and reranking.
- generation: provider-neutral inference and citation assembly.
- datasets: curation, snapshots, splits, checks and export.
- training: training jobs, configs, checkpoints and adapter metadata.
- evaluation: test sets, metrics, human annotations and regression.
- models: registry and deployment eligibility.
- audit: event trail and administrative review.
- system: health, readiness and operational metrics.

Keep route handlers thin. Domain logic belongs in services; persistence in repositories; external systems behind adapters. Validate inbound/outbound schemas.

### 3.3 Data and storage
- PostgreSQL: canonical metadata, users, permissions, sources, document versions, claims, jobs, evaluations and model registry metadata.
- pgvector: embeddings and approximate nearest-neighbor indexes if workload tests validate it.
- PostgreSQL full-text search: lexical retrieval; combine with vector search for hybrid retrieval.
- Object storage: original files, normalized artifacts, OCR output, dataset snapshots, checkpoints and large evaluation artifacts.
- Optional graph database/RDF store: only when entity/relationship queries justify the operational cost.

Never keep the only copy of source knowledge as vectors. Preserve original bytes or durable source URL plus checksum and extraction record.

## 4. Canonical knowledge model

Suggested logical entities; exact SQL schema requires review:
- Source: source_id, source_type, canonical_url, publisher, author, published_at, updated_at, retrieved_at, license, rights_status, trust_level.
- Document: document_id, source_id, title, language, mime_type, checksum, storage_uri, current_version_id.
- DocumentVersion: version_id, document_id, version_label, content_hash, extracted_at, parser_name/version, extraction_status.
- KnowledgeRecord: record_id, record_type, title, body, summary, category_id, language, review_status, creator and timestamps.
- Evidence: evidence_id, record_id, document_version_id, page/section, character range, quoted span and locator.
- Tag / RecordTag: controlled vocabulary.
- Relationship: subject, predicate, object, evidence, confidence and review state.
- Chunk: chunk_id, document_version_id, ordinal, text, token_count, chunking_strategy_version, source locator.
- Embedding: embedding_id, chunk_id, provider, model, dimensions, vector, created_at, index_version.
- IngestionJob: job_id, source_id, state, attempts, idempotency_key, error and timestamps.
- Dataset / DatasetVersion / DatasetExample / DatasetSplit: versioned training and evaluation data.
- TrainingRun / Checkpoint / Adapter / ModelVersion: reproducible model lineage.
- EvaluationRun / EvaluationCase / MetricResult / HumanReview: measured quality.
- AuditEvent: actor, action, resource, before/after references, timestamp and request_id.

Every knowledge claim must trace to evidence. Model-generated summaries are derivative content and retain source links.

## 5. Ingestion lifecycle

1. Register source, owner, license, terms, jurisdiction and access policy.
2. Fetch/upload through an approved connector; preserve original bytes or canonical URL and checksum.
3. Scan for malware and MIME mismatch; enforce size and decompression limits.
4. Parse by MIME type; OCR scanned pages; extract tables and structure.
5. Normalize while preserving page, heading, table and source locators.
6. Detect exact and near duplicates.
7. Detect language; extract title, author, date, publisher, version and license.
8. Check quality: empty pages, extraction coverage, OCR confidence, encoding and suspicious instructions.
9. Human review for trust, rights, sensitive data and high-impact sources.
10. Create immutable document version and evidence locators.
11. Chunk with versioned strategy; embed; build lexical/vector indexes.
12. Record embedding model, dimensions, parser/chunker versions and index build ID.
13. Publish approved records; retain rejected/quarantined states and reasons.

Workers need retries, idempotency, dead-letter handling, bounded concurrency, progress events and safe reprocessing.

## 6. Retrieval and generation lifecycle (RAG)

1. Authenticate caller and derive tenant/document ACL filters.
2. Normalize query and optionally rewrite it.
3. Search lexical and vector indexes.
4. Fuse rankings (e.g. reciprocal rank fusion) and optionally rerank.
5. Enforce source trust, freshness, permissions and citation requirements.
6. Assemble bounded context with source locators and untrusted-data delimiters.
7. Call the model through provider adapter.
8. Validate structured output and citations; verify record IDs/URLs server-side.
9. Return answer, citations, evidence and abstention reason when evidence is insufficient.
10. Log request IDs, model/index versions, retrieval IDs, latency and cost metadata while minimizing sensitive prompt retention.

RAG does not update model parameters. It supplies external evidence at inference time.

## 7. Model learning and training lifecycle (separate from RAG)

Training is optional and enabled only after rights, quality and evaluation gates:
- Dataset curation: approved examples/corpus, rights and provenance, deduplication, PII filtering, quality and contamination checks.
- Dataset versioning: immutable snapshot and train/validation/test splits; avoid leakage by source/time/entity where appropriate.
- Continued pretraining: domain corpus, tokenizer/base compatibility, significant compute and forgetting evaluation.
- Supervised fine-tuning: input/output demonstrations for task behavior and format.
- PEFT/LoRA/QLoRA: adapter training on frozen base model; record base revision, adapter config, precision, hardware, seed and dependencies.
- Preference optimization (e.g. DPO): only after reliable preference pairs and a strong supervised baseline.
- Training from scratch: separate research program requiring licensed large-scale data, compute, distributed training, tokenizer design, safety work and extensive evaluation.

For every run preserve dataset version/checksums, rights approvals, base model/revision/license/tokenizer, code commit, dependency lockfile, hardware, hyperparameters, seeds, checkpoints, evaluation and model card.

Training changes model parameters or adapters. Adding a document to RAG does not train the model.

## 8. Evaluation

Evaluate subsystems independently:
- Ingestion: extraction coverage, OCR error, metadata completeness, duplicate rate, parser failure.
- Retrieval: Recall@k, Precision@k, MRR, nDCG, ACL correctness and freshness.
- Generation: groundedness/faithfulness, answer relevance, citation precision/recall, abstention and contradiction rate.
- Training: held-out task score, robustness, safety, regression, contamination and forgetting.
- Operations: latency percentiles, throughput, error rate, queue age, storage growth and cost per successful task.
- Human review: domain accuracy and evidence adequacy.

Maintain stable golden sets, separate tuning from final test data, and treat automated LLM judges as supporting—not absolute—ground truth.

## 9. Security, privacy and governance

Threat model:
- Direct/indirect prompt injection in prompts and retrieved documents.
- Poisoned training data and compromised source supply chains.
- Cross-tenant retrieval leakage and broken object-level authorization.
- Insecure output handling and unsafe tool invocation.
- SSRF and unsafe URL ingestion.
- Malware, archive bombs, parser exploits and OCR abuse.
- PII leakage, secrets in logs, retention and deletion obligations.
- Model/data licensing and copyright restrictions.
- Denial of service and runaway inference/worker costs.
- Backup exposure and compromised credentials.

Controls:
- Least privilege and deny-by-default.
- Enforce document ACLs before context assembly.
- Separate trusted system instructions from untrusted retrieved text.
- Schema validation, allowlisted tools, server-side authorization and human approval for consequential actions.
- Source allowlists/rate limits and safe URL fetcher.
- File scanning, sandboxed parsers, size/time limits.
- Encryption, secret manager and rotation.
- Audit logs, retention policy and data-subject workflows.
- Training-data approval and reproducible provenance.
- Red-team tests and incident response.

Never rely on the model prompt as the security boundary.

## 10. Deployment and operations

Target components:
- Frontend build with CDN/edge delivery.
- FastAPI service behind TLS reverse proxy/load balancer.
- PostgreSQL with backups, migrations and monitoring.
- Object storage for documents and artifacts.
- Queue broker and workers for ingestion, indexing, evaluation and training.
- Optional isolated GPU worker pool, separate from normal API serving.
- Telemetry with traces, metrics and structured logs.
- CI: lint, type checks, unit/integration tests, migration tests, dependency/secret/container scanning.
- Staging, canary rollout, rollback and disaster-recovery drills.

Separate API, background worker, scheduled jobs and GPU training worker profiles. Do not run long training jobs inside HTTP request workers.

## 11. Phased implementation recommendation

### Phase 0 — Requirements and governance
Confirm roles, data types, rights, volume, languages (Thai/English), deployment constraints, security and cost.

### Phase 1 — Real application foundation
Build authentication, modular FastAPI, frontend, PostgreSQL, object storage, migrations, audit trail and CRUD for sources/documents/knowledge records.

### Phase 2 — Controlled ingestion
Add parsing/OCR, metadata, deduplication, review queue, source versioning and job observability.

### Phase 3 — Search and RAG
Add full-text search, embeddings, pgvector or selected vector engine, hybrid retrieval, citations, permissions, abstention and RAG evaluation.

### Phase 4 — Knowledge graph
Only after baseline RAG evaluation demonstrates need; add entity resolution, graph schema, GraphRAG and graph evaluation.

### Phase 5 — Training data and experiments
Add dataset curation/versioning, MLflow or equivalent, model registry, reproducible training jobs, LoRA/QLoRA and held-out evaluation.

### Phase 6 — Production hardening
Scale workers, disaster recovery, privacy workflows, red-team tests, observability SLOs, cost controls and runbooks.

## 12. Open decisions and research gaps

- Frontend framework and hosting.
- Identity provider and multi-tenant model.
- Managed vs self-managed PostgreSQL; pgvector vs dedicated vector DB.
- Object storage and retention.
- Queue broker and orchestration.
- Parser/OCR and Thai-language quality.
- Graph database necessity and ontology scope.
- OpenAI vs self-hosted model mix based on privacy, quality, latency, cost and license.
- Training compute and model-license requirements.
- Backup/recovery objectives, data residency and compliance.
- Dataset rights, consent, PII handling and retention.
- Model evaluation benchmarks for Thai and domain-specific use.
- Full lifecycle sources for pretraining, tokenizer training, distributed training, RLHF, distillation and catastrophic forgetting.

## 13. Source map

- FastAPI modular apps: https://fastapi.tiangolo.com/tutorial/bigger-applications/
- FastAPI deployment: https://fastapi.tiangolo.com/deployment/concepts/
- OpenAI Responses: https://developers.openai.com/api/reference/responses/overview
- OpenAI embeddings: https://developers.openai.com/api/docs/guides/embeddings
- OpenAI retrieval: https://developers.openai.com/api/docs/guides/retrieval
- PostgreSQL full-text search: https://www.postgresql.org/docs/current/textsearch-indexes.html
- pgvector: https://github.com/pgvector/pgvector
- RAG paper: https://arxiv.org/abs/2005.11401
- GraphRAG: https://github.com/microsoft/graphrag
- NIST GenAI Profile: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- OWASP LLM risks: https://owasp.org/projects/top-10-for-large-language-model-applications
- OpenTelemetry: https://opentelemetry.io/docs/concepts/

## 14. Change log

### 2026-12-15 — Initial target architecture
- Defined independent frontend, API, persistence, ingestion, retrieval, training, evaluation, governance and operations responsibilities.
- Linked this document to the separate AI research catalog.
- Explicitly separated RAG from parameter-changing model training.
- No application code, schema migration, deployment, model training or live integration was executed.


## 15. Backend and External Integration Architecture (expanded)

This section makes the backend and external-service boundary explicit. These are separate architectural capabilities, not one combined service.

### 15.1 Backend capability map

| Capability | Responsibility | Owns | Must not own |
|---|---|---|---|
| API Gateway / FastAPI | HTTP entry point, schema validation, routing, request IDs | API contracts and request lifecycle | Domain persistence rules or provider secrets in client |
| Identity & Access | Authentication, roles, tenant and document permissions | Identity mapping and authorization decisions | Model-generated access decisions |
| Knowledge Domain | Sources, documents, claims, tags, evidence and versions | Canonical knowledge records | Embedding/vector index as canonical truth |
| Ingestion Orchestrator | Accept jobs, enqueue, retry, idempotency and status | Job lifecycle | Long-running parsing inside HTTP requests |
| Parsing/OCR Workers | Extract text, structure, tables and page locators | Extraction artifacts and parser metadata | Trust approval or publishing policy |
| Indexing Worker | Chunk, embed and build search indexes | Derived chunk/embedding/index versions | Canonical source ownership |
| Retrieval Service | ACL-filtered lexical/vector/hybrid search and reranking | Retrieval plan and evidence set | User identity or bypassing ACL checks |
| Generation Service | Compose context, call model adapter, validate citations | Generation request and response contract | Direct unreviewed writes to trusted knowledge |
| Dataset Service | Approved training/evaluation examples and snapshots | Dataset lineage, splits and rights metadata | RAG index lifecycle |
| Training Orchestrator | Submit isolated training jobs and capture runs | Training lifecycle and checkpoints metadata | API request worker execution |
| Evaluation Service | Run retrieval/model regression and human review | Test cases, metrics and acceptance gates | Self-certifying model quality |
| Audit/Observability | Audit events, traces, metrics and logs | Operational evidence and retention | Sensitive prompt/content collection without policy |

Each row is an independently testable capability. Deployments may colocate several modules initially, but code ownership, interfaces, permissions and lifecycle boundaries remain explicit.

### 15.2 Backend request and job lifecycle

Synchronous request:
1. Receive HTTP request and assign request/correlation ID.
2. Authenticate caller; resolve tenant and scopes.
3. Validate request schema and enforce rate/body limits.
4. Authorize action and resource access.
5. Execute bounded domain operation or create a job.
6. Persist state transactionally; use an outbox or equivalent reliable dispatch pattern where DB-to-queue consistency matters.
7. Return typed response with resource/job ID.
8. Emit audit event and telemetry without leaking secrets or unnecessary content.

Asynchronous job:
1. API creates durable job record and idempotency key.
2. Dispatcher publishes job reference to queue.
3. Worker claims job with lease/visibility timeout.
4. Worker validates permissions and input version again.
5. Execute one bounded stage; persist checkpoint/progress.
6. Retry transient errors with bounded exponential backoff and jitter.
7. Route poison/permanent failures to dead-letter handling.
8. Make every stage idempotent; avoid duplicate documents, chunks, embeddings or training runs.
9. Expose status, cancellation policy and safe retry controls.
10. Record provenance and audit trail for every state transition.

### 15.3 External services and adapter boundaries

| External capability | Example provider/system | Adapter contract | Data crossing boundary | Key controls |
|---|---|---|---|---|
| Hosted LLM inference | OpenAI and other model APIs | generate(), stream(), structured_output() | Prompt/context and response | Secret manager, data policy, timeout, budget, redaction |
| Embeddings | OpenAI or local embedding model | embed(texts, model_version, dimensions) | Text and vectors | Model/version pinning, dimensions, residency, re-embedding |
| Reranking | Hosted or self-hosted reranker | rerank(query, candidates) | Query and candidate snippets | ACL filtering before call, payload minimization |
| MCP tools | Authorized remote MCP servers | discover/call with explicit tool schema | Tool-specific inputs/results | Allowlist, per-tool scopes, confirmation for consequential actions |
| Source connectors | GitHub, websites, cloud drives, internal repositories | fetch/list/change events | URLs, files, metadata | OAuth scopes, SSRF defense, source ACL, rate limits |
| Object storage | S3-compatible or managed object store | put/get/delete/version | Original files and artifacts | Private buckets, encryption, signed URLs, lifecycle policies |
| Relational/vector storage | PostgreSQL/pgvector or managed database | repository/query interfaces | Metadata, content refs, vectors | Network isolation, migrations, backups, tenant filters |
| Queue/worker platform | Redis/RabbitMQ/cloud queue | enqueue/ack/retry | Job IDs and minimal payload | Authenticated broker, DLQ, retention, idempotency |
| OCR/document parsing | Local parser or external OCR API | extract(file_ref, options) | Documents/pages | Malware scanning, sandboxing, retention and privacy |
| Telemetry | OpenTelemetry-compatible backend | export traces/metrics/logs | Operational metadata | PII scrubbing, sampling, access controls |
| Experiment/model registry | MLflow or equivalent | log_run/register_model | Configs, metrics, artifacts | Artifact ACL, immutable lineage, model license |
| Deployment platform | Container host / cloud runtime | deploy/health/rollback | Build artifacts and config | CI identity, signed artifacts, secret isolation |

An adapter translates provider-specific behavior into an internal contract. It must not become the canonical owner of knowledge or redefine IRIS core responsibilities.

### 15.4 External integration lifecycle

1. Register an integration with a stable integration ID and one capability per adapter.
2. Define input/output schema, auth method, scopes, data classification and timeout.
3. Store credentials in a secret manager; never in frontend bundles, repository files or ordinary database rows.
4. Validate provider endpoint, TLS, allowed hostnames and redirect behavior.
5. Apply least-privilege scopes, quotas, rate limits, circuit breakers and bounded retries.
6. Normalize provider errors into stable internal error categories while retaining redacted diagnostics.
7. Version adapter contract and provider API version independently.
8. Run contract tests, failure tests and permission tests before enabling.
9. Emit integration health and usage metrics.
10. Support disable/rotate/rollback without deleting canonical knowledge.

### 15.5 Security boundary rules

- Retrieved documents, web pages, tool outputs and external connector payloads are untrusted data.
- The model cannot grant itself permissions; backend authorization is authoritative.
- Apply document and tenant ACL filters before sending snippets to any model or reranker.
- Treat remote MCP/tool calls as privileged operations: explicit allowlist, narrow scopes, validation, audit, and human confirmation for high-impact actions.
- Protect URL ingestion against SSRF, private-network access, DNS rebinding and unsafe redirects.
- Never log API keys, bearer tokens, raw credentials or full sensitive document content by default.
- External provider outage must not corrupt canonical records; queue and retry only safe idempotent work.
- Provider substitution requires evaluation and compatibility testing; matching API shape does not guarantee matching model behavior.

### 15.6 Minimum backend and external integration tests

- API schema and authorization tests for every route.
- Cross-tenant and document-level ACL negative tests.
- Queue duplicate delivery, worker crash, retry, timeout and dead-letter tests.
- Ingestion replay/idempotency and content checksum tests.
- Provider contract tests with mocked and sandbox environments.
- Secret redaction and log inspection tests.
- SSRF and malicious document/parser tests.
- Rate-limit, quota exhaustion and circuit-breaker tests.
- External provider outage and recovery tests.
- Migration, backup restore and data consistency tests.
- RAG citation/permission regression tests after any adapter or provider change.

### 15.7 Additional sources for backend and external integration

- FastAPI Bigger Applications: https://fastapi.tiangolo.com/tutorial/bigger-applications/ — official modular routing guidance.
- FastAPI Dependencies: https://fastapi.tiangolo.com/tutorial/dependencies/ — dependency injection and reusable request-scoped behavior.
- FastAPI Background Tasks: https://fastapi.tiangolo.com/tutorial/background-tasks/ — small in-process tasks; use a separate worker/queue for heavier distributed work.
- FastAPI Deployment Concepts: https://fastapi.tiangolo.com/deployment/concepts/ — production process and deployment concerns.
- OpenAI Tools: https://developers.openai.com/api/docs/guides/tools — built-in tools, function calling and MCP.
- OpenAI API reference: https://developers.openai.com/api/reference/ — endpoint and schema reference; pin the exact API contract used.
- Model Context Protocol specification: https://modelcontextprotocol.io/specification/ — protocol specification; pin protocol revision and review security guidance.
- OWASP SSRF Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html — URL fetcher and connector threat controls.
- OpenTelemetry concepts: https://opentelemetry.io/docs/concepts/ — traces, metrics, logs and context propagation.

### 15.8 Implementation sequencing for backend and external services

1. Implement FastAPI modular monolith and PostgreSQL repositories before splitting services.
2. Add auth/authorization and audit trail before external ingestion or model calls.
3. Add object storage and asynchronous job queue before OCR/large file processing.
4. Add parser and indexing workers behind stable job contracts.
5. Add provider-neutral LLM and embedding interfaces; implement one provider adapter at a time.
6. Add MCP and source connectors only with scoped credentials and integration tests.
7. Add telemetry, quotas, retries, circuit breakers and runbooks before production scale.
8. Split services or add orchestration only when measured load, isolation or ownership requirements justify it.

### 15.9 Change log — backend/external expansion (2026-12-15)
- Added independent backend capability map and synchronous/asynchronous lifecycles.
- Added external provider inventory and adapter contracts.
- Added integration security boundary, operational controls and test matrix.
- Clarified that modules may initially deploy together without merging their capability identities.
- No backend code, external credentials, live connectors or deployments were created by this documentation update.
