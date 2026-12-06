# PML Master Roadmap

> Status: Planning baseline / proposal. This document describes the intended whole system. It is not evidence that any component has been implemented.
> Repository: `prasong-me/Portable-Memory-Ledger`
> Project: Portable Memory Ledger (PML)

## 1. Mission and target outcome

PML is a portable, auditable memory and execution system that allows different AI models and providers to continue work from a shared, externally stored project state.

The authoritative project state must live in PML storage, not in a chat transcript, model context window, provider memory feature, or a single AI vendor.

PML must support:

- continuity across sessions, models, providers, projects, and devices;
- globally unique identities for every independently trackable data object;
- traceability from origin through relationships, transformations, decisions, effects, and lifecycle end state;
- preservation of raw evidence and provenance;
- current-state views derived from an auditable event history;
- non-linear work across multiple concurrent topics and unfinished tasks;
- AI freedom to design task-specific routes while keeping execution state and final acceptance under backend/controller authority;
- export, import, backup, recovery, and handoff using documented, provider-neutral formats.

## 2. Non-negotiable design constraints

1. **Single-user-first:** deliver a reliable personal system before considering team or enterprise features.
2. **Cloud-first, mobile-controlled:** the user's phone is the control surface; no continuously running personal PC or second device is required.
3. **Free-first:** target infrastructure cost is 0 THB/month. No paid resource, upgrade, always-on service, or charge-triggering action without explicit approval.
4. **On-demand operation:** avoid keepalive traffic, unnecessary polling, and permanently running compute where serverless or scale-to-zero options suffice.
5. **Provider portability:** keep canonical data formats and APIs independent of any one cloud or AI provider.
6. **Evidence before assertion:** distinguish observed facts, inference, proposal, and unverified state.
7. **Human authority:** the owner controls objectives, permissions, risk acceptance, and consequential decisions.
8. **No premature implementation:** architecture, data contracts, dependencies, and acceptance criteria are designed before infrastructure and application components are built.
9. **No silent history rewriting:** corrections, rollback, and recovery must preserve audit history.
10. **No forced linear workflow:** roadmap dependencies are real constraints, not a rule that unrelated work must wait.

## 3. System context and high-level architecture

PML is composed of cooperating layers. The boundaries are logical and may initially share one managed PostgreSQL service where that reduces cost and operational complexity.

### 3.1 Data foundation

- **Object Storage:** canonical location for original files, attachments, exports, and large immutable artifacts.
- **Relational Store:** canonical structured records, identifiers, metadata, permissions, transactions, and derived current-state projections.
- **Event Ledger:** append-only record of meaningful observations, actions, decisions, state transitions, and outcomes.
- **Relationship / Knowledge Graph:** entities and directed relationships connecting records across topics and projects. It may begin as node and edge tables in PostgreSQL.
- **Metadata Catalog and Lineage:** schemas, source details, ownership, version, provenance, transformations, and references to stored artifacts.
- **Vector / Semantic Index:** optional derived index for semantic retrieval. It must be rebuildable from canonical records and must not become the source of truth.

### 3.2 Integration and access layer

- Unified ID and metadata contracts across all stores.
- Unified Data Access API for controlled reads and writes.
- Integration adapters / pipelines to connect object storage, relational data, event ledger, graph, catalog, and external providers.
- Validation at system boundaries; no component should bypass the canonical write path.
- Provider adapters must be replaceable without changing canonical PML records.

### 3.3 AI and execution layer

- **AI reasoning agent:** interprets the objective, analyzes context, proposes a task-specific route, and performs permitted work.
- **Execution Controller / Backend:** owns the active execution instance, authoritative route version, task state, permissions, and acceptance evaluation.
- **Tool / Provider Gateway:** exposes approved capabilities through scoped adapters and records relevant operations.
- **Context Builder:** retrieves only the records needed for the current task, with references back to canonical sources.
- **Audit and Evidence Collector:** records tool outcomes, source evidence, decisions, and execution results.

### 3.4 User interaction layer

- Mobile-friendly control panel for status, search, approvals, task selection, history, and handoff.
- Human-readable project and topic views over the same underlying data network.
- Import/export and recovery controls.
- No assumption that the user must operate a desktop computer.

## 4. Canonical identity, data, and traceability model

Every independently identifiable or trackable object must have a globally unique ID across the PML system, not merely a local row ID or process code.

The initial model must consider IDs for:

- projects, topics, tasks, work items, and execution instances;
- raw artifacts, files, signals, observations, and evidence;
- knowledge records, concepts, entities, and relationships;
- events, decisions, approvals, and state transitions;
- routes, route revisions, checkpoints, snapshots, and handoffs;
- schemas, versions, integrations, provider resources, and test results.

Each record should support, as applicable:

- stable global ID and record type;
- schema/type version;
- created time and source time, when different;
- origin/source reference and provenance;
- author/actor/agent identity;
- project/topic/task relationships;
- parent, predecessor, successor, and derived-from links;
- lifecycle status and end-state reference;
- integrity metadata such as content hash where appropriate.

**ID format is an open design decision.** Compare UUIDv7, ULID, and other suitable standards before freezing the canonical ID specification. Define collision handling, import behavior, cross-provider preservation, and rules for externally sourced IDs.

Traceability must work in both directions:
- backward: from an outcome or record to its origin and supporting evidence;
- forward: from an origin to derived records, decisions, effects, and final lifecycle state.

Relationships must be first-class records with their own IDs where they need independent audit, provenance, or lifecycle tracking.

## 5. Canonical record categories

The data model must keep these categories distinct while linking them:

1. **Raw evidence:** original user input, source documents, tool outputs, logs, and observed signals.
2. **Normalized records:** parsed and validated representations that retain a reference to the raw source.
3. **Knowledge:** reusable facts, concepts, definitions, methods, and conclusions with evidence and confidence/status.
4. **Relationships:** explicit links between records, including relationship type and provenance.
5. **Events:** immutable history of what happened.
6. **Decisions:** choices, rationale, alternatives, evidence, decision authority, and status.
7. **Current state:** queryable projections derived from accepted events and decisions.
8. **Execution records:** objectives, routes, tool calls, results, checkpoints, and acceptance outcomes.
9. **Snapshots and exports:** versioned recovery and portability artifacts.

Do not duplicate source artifacts unnecessarily. Store the canonical artifact once and reference it from related records.

## 6. Operating roles and data authority

The conceptual roles previously discussed must be translated into explicit interfaces and permissions:

- **Database / Data Writer:** the controlled write boundary. It validates schemas, IDs, provenance, and destination, then persists accepted records. Analysis agents must not bypass this boundary for canonical writes.
- **Aili / Analysis role:** decomposes objectives, identifies missing information, researches and analyzes evidence, proposes normalized records, and works with the data writer to submit them to the correct fields.
- **Sec / Control and validation role:** checks coverage and completeness with the analysis role, checks persistence and schema completeness with the data writer, and records validation results.
- **Human owner:** resolves ambiguity, approves consequential decisions, and defines risk and acceptance policy.
- **AI Systems Architect / Operational Agent:** designs and implements the system within authorization, maintains technical coherence, and reports evidence and limitations.

These are logical responsibilities, not a requirement to run four separate AI models or services. Their implementation may be modules, agents, services, or explicit review stages.

Canonical writes require validation and provenance. A record's evidential status must distinguish source evidence, verified fact, inference, and proposal.

## 7. Work lifecycle and non-linear operation

### 7.1 Fixed lifecycle contract

The project has a previously agreed core operating cycle numbered **0–7**, intended to remain one fixed lifecycle rather than being redesigned opportunistically.

The exact names, transition rules, and acceptance conditions for stages 0–7 must be recovered from the owner's established specification before implementation. This roadmap deliberately does not invent those labels.

Once recovered, define:
- lifecycle state definitions and allowed transitions;
- required inputs and outputs for each stage;
- role permissions and validation responsibilities;
- event types emitted at transitions;
- failure, retry, pause, resume, and completion behavior;
- cross-links to tasks, evidence, decisions, and execution instances.

### 7.2 Non-linear work graph

The lifecycle must coexist with non-linear work:

- multiple topics and tasks may remain active at once;
- switching topics does not close or cancel earlier work;
- dependencies and relationships are explicit rather than inferred from conversation order;
- unfinished work retains status and can be resumed;
- the owner may move between topics freely;
- the system must not force a global project into one linear checklist.

### 7.3 Task-specific AI routes

- AI may choose and revise its proposed method, tool selection, and task order for a particular objective.
- Each route is scoped to an execution instance and stored by the backend.
- The backend/controller owns the active route and execution state.
- AI route changes are proposals with reasons and evidence; the controller decides whether to apply them.
- The route need not remain in the AI context after the task, because the authoritative route and snapshots are stored externally.
- Final status is evaluated against task-specific acceptance criteria as **PASS**, **FAIL**, or **PENDING / UNVERIFIABLE**.
- The AI must not self-certify completion.

Security, authorization, cost, privacy, and irreversible-action boundaries remain enforced regardless of route flexibility.

## 8. State, history, checkpoint, and recovery model

Use event-sourced history with derived read models:

- append-only events are the durable history of meaningful changes;
- current state and dashboards are projections that can be rebuilt;
- event schema versions and migration rules must be explicit;
- idempotency keys prevent duplicate writes and repeated actions;
- concurrency controls prevent silent overwrites;
- snapshots/checkpoints accelerate recovery but do not replace the event history;
- rollback creates compensating or restoration events instead of erasing history;
- distinguish state rollback, process rollback, and raw-data recovery.

The portable package is expected to evolve from this conceptual structure:

```text
PML Package
  manifest.json
  current_state.json
  events.jsonl
  relationships.jsonl
  knowledge/
  processes/
  snapshots/
  schemas/
  artifacts/        # optional export payloads or references
  decisions/
  handoffs/
```

The exact package contract, file formats, schema registry, and compatibility rules must be designed and tested before being declared stable.

## 9. Security, privacy, and governance

Design before deployment:

- account and service identity model;
- least-privilege provider permissions;
- secret and credential handling;
- encryption in transit and at rest;
- private-by-default storage and repository settings where appropriate;
- data classification and retention rules;
- approval gates for paid, destructive, external, or irreversible actions;
- audit coverage for reads and writes where proportionate;
- access revocation and incident recovery;
- safe handling of untrusted source content and tool-returned instructions.

The AI's project role never grants permissions beyond the connected account and explicitly authorized scope.

## 10. Provider and deployment strategy

### 10.1 Provider-neutral design

Define canonical schemas and API contracts first. Provider selection must satisfy cost, region, portability, privacy, and operational constraints.

### 10.2 Candidate service roles

- **Neon:** candidate for managed PostgreSQL and potentially object storage/functions, subject to current quota, region, free-plan, and account verification.
- **AWS:** candidate for a separate backup destination or selected storage services only after account eligibility, cost, and permissions are verified.
- **Railway:** candidate for application hosting only if a real deployment need exists and free-tier behavior is sufficient.
- **Supabase:** optional alternative or specialized service; avoid duplicating database/auth/storage capabilities without a defined need.
- **GitHub:** source code, schemas, documentation, issues, and change history. GitHub is not the production memory database or independent disaster-recovery destination.

No project, database, bucket, VM, paid plan, or scheduler is implied to exist. No provider resource should be created as part of this planning document.

### 10.3 Deployment constraints

- Prefer managed/serverless/scale-to-zero services initially.
- Avoid a continuously running VM until measured requirements justify it.
- Keep the phone as the management interface, not the compute host.
- Keep infrastructure definitions and provider configuration documented and reproducible.
- Separate production data from test fixtures and repository experiments.

## 11. Backup, portability, and disaster recovery

The target is an independently recoverable copy, not merely another service under the same failure domain.

Plan for:
- scheduled backup target of approximately every 7 days, with the exact schedule and retention policy to be approved;
- backup of structured data, raw artifacts, event history, schemas, configuration, and source code as appropriate;
- encryption, integrity checks, manifest, and completion report;
- an independent destination with separately verified access;
- restore drills that verify usable data, relationships, event continuity, and package integrity;
- documented recovery point and recovery time objectives;
- provider-neutral export and import tests.

A backup is not considered verified until a restore test succeeds. A snapshot stored only beside the primary data is not sufficient disaster recovery.

## 12. Testing and acceptance strategy

Testing is cross-cutting and begins with contracts, not only after deployment.

Required test families:

- schema and ID uniqueness/traceability tests;
- provenance and raw-to-normalized lineage tests;
- relationship integrity and graph traversal tests;
- event ordering, append-only, idempotency, and concurrency tests;
- projection rebuild and snapshot consistency tests;
- route revision, authorization, and acceptance-controller tests;
- import/export and cross-provider portability tests;
- backup integrity and actual restore tests;
- permission, privacy, secret-handling, and destructive-action safeguards;
- mobile usability, offline/reconnect, and interrupted-session resume tests;
- quota, scale-to-zero, and cost-boundary tests.

Each subsystem must have explicit acceptance criteria and evidence. Use PASS, FAIL, or PENDING / UNVERIFIABLE; do not mark a feature complete based only on code existing.

## 13. Roadmap workstreams and delivery gates

The following workstreams are coordinated by dependencies. They are not a rigid global sequence; independent design and validation tasks may proceed in parallel.

### Workstream A — Requirements and system contract
- Consolidate all prior decisions, requirements, terminology, constraints, and unresolved questions.
- Recover the exact fixed 0–7 lifecycle definition.
- Define glossary, system boundaries, threat model, success criteria, and non-goals.
- **Gate A:** owner-approved system requirements baseline.

### Workstream B — Canonical identity and data contracts
- Define global ID policy and identity lifecycle.
- Define core record types, metadata envelope, provenance, relationships, and schema versioning.
- Define canonical event, decision, route, and state-transition contracts.
- **Gate B:** reviewed schemas and traceability test cases.

### Workstream C — Storage foundation
- Compare provider options against free-first and mobile-only constraints.
- Select the initial relational store and object storage arrangement only after account/quota/region verification.
- Define access API, backup boundary, and environment separation.
- **Gate C:** approved storage design and verified cost boundary before provisioning.

### Workstream D — Event and state engine
- Implement append-only event persistence.
- Implement idempotent writes, version checks, and derived current-state projections.
- Implement checkpoint/snapshot creation and replay.
- **Gate D:** event replay and state reconstruction tests pass.

### Workstream E — Relationships, catalog, and knowledge
- Implement node/edge relationship model.
- Implement metadata catalog, provenance, and lineage.
- Define knowledge record lifecycle and evidence status.
- Add semantic/vector retrieval only when it solves a demonstrated retrieval need.
- **Gate E:** cross-project traceability and provenance tests pass.

### Workstream F — Ingestion and validation roles
- Define source capture and raw artifact handling.
- Implement analysis proposals and database-controlled canonical writes.
- Implement completeness and consistency checks for the Sec/control role.
- **Gate F:** evidence-to-record trace and validation workflow passes.

### Workstream G — Execution and AI continuity
- Define task, execution instance, route, route revision, checkpoint, and handoff models.
- Implement controller authority, scoped tools, approvals, and acceptance evaluation.
- Implement context retrieval and resume from persisted state.
- **Gate G:** interrupted task can resume and final status is evidence-based.

### Workstream H — Provider integration and portability
- Build provider adapters and unified access interfaces.
- Define import/export package and version compatibility.
- Verify provider replacement without changing canonical IDs or record meaning.
- **Gate H:** export/import round trip and adapter contract tests pass.

### Workstream I — User interface and operations
- Build a mobile-first status and control interface.
- Add search, topic/task views, approvals, history, handoff, and recovery controls.
- Add operational monitoring and actionable failure reports without always-on polling.
- **Gate I:** owner can inspect and control the system from a phone.

### Workstream J — Backup, recovery, and hardening
- Configure an independent backup destination after approval.
- Automate backup verification and reporting.
- Run restore drills and security/permission tests.
- **Gate J:** independently restored PML instance passes integrity checks.

### Workstream K — Release and evolution
- Establish release/version policy and migration process.
- Run end-to-end acceptance against the complete lifecycle.
- Document operational procedures and provider/model handoff.
- Consider team/enterprise expansion only after the single-user system is stable.
- **Gate K:** owner accepts the complete end-to-end system.

## 14. Dependency map

High-level dependency relationships:

- Requirements baseline informs all contracts and acceptance criteria.
- Identity and metadata contracts are prerequisites for reliable cross-system linking.
- Storage foundation supports event ledger, artifacts, catalog, and current state.
- Event contracts support audit, replay, checkpoints, and execution history.
- Relationship and catalog contracts depend on stable IDs and metadata.
- Execution controller depends on task, route, event, permission, and acceptance contracts.
- AI context retrieval depends on canonical storage and relationship/query interfaces.
- Mobile UI depends on stable APIs and authorization boundaries.
- Disaster recovery depends on complete canonical data inventory and an independent destination.
- Release acceptance depends on end-to-end tests across all critical workstreams.

Parallelizable examples: threat modeling, mobile interaction sketches, provider quota research, lifecycle-spec recovery, and schema review can proceed alongside one another without prematurely provisioning services.

## 15. Decision register — unresolved before implementation

The following are deliberately open and must not be guessed:

1. Exact stage names and transition rules for the fixed lifecycle 0–7.
2. Final global ID format and external-ID mapping policy.
3. Canonical schema registry and compatibility/migration policy.
4. Initial cloud region and provider selection after live quota and cost verification.
5. Whether object storage begins with the same provider or a separate provider.
6. Independent backup destination and retention policy.
7. Data classification, retention, deletion, and export policy.
8. Exact permission matrix for AI, database writer, analysis role, controller, and owner.
9. Acceptance criteria and recovery objectives for the first usable release.
10. Which UI functions are essential for the first mobile MVP.

## 16. Current repository and implementation status

Observed at roadmap drafting time:

- Repository: `prasong-me/Portable-Memory-Ledger`
- Default branch: `main`
- Planning branch: `planning/master-roadmap`
- Existing files on main: `README.md`, `IDENTITY.md`, `AGENTS.md`, `.gitignore`
- No PML database, object storage bucket, production event ledger, knowledge graph, metadata catalog, execution controller, scheduler, or independent backup destination has been verified in this repository.
- No application implementation or deployed PML service is established by this roadmap.

This status must be refreshed from the repository and provider tools before each implementation decision.

## 17. How this roadmap is governed

- This is the system-wide planning baseline, not a task checklist that forces sequential work.
- Keep workstreams, decisions, dependencies, blockers, and evidence connected.
- Changes to core architecture or non-negotiable constraints require explicit owner review.
- Update this roadmap when an approved decision changes scope, architecture, dependency, or acceptance criteria.
- Keep implementation status separate from planned capability.
- Do not mark a gate passed until its evidence is recorded and independently checked.
- Preserve superseded decisions and explain why they changed rather than silently erasing history.


## 18. Parallel workbench and screen architecture

The system-wide roadmap is organized into parallel work lanes with dedicated screens. The detailed screen and execution model is maintained in [PARALLEL_WORKSTREAMS.md](./PARALLEL_WORKSTREAMS.md).

The lane model is a presentation and coordination layer over shared canonical PML records. It does not create one database per lane and does not replace the system architecture or acceptance gates.

### Workstream-to-lane crosswalk

| Master roadmap workstream | Parallel lane | Dedicated screen |
|---|---|---|
| A — Requirements and system contract | L01 | Requirements & Lifecycle |
| B — Canonical identity and data contracts | L02 | Identity & Data Contracts |
| C — Storage foundation | L03 | Storage & Infrastructure |
| D — Event and state engine | L04 | Event, State & Recovery Engine |
| E — Relationships, catalog, and knowledge | L05 | Knowledge & Relationship Network |
| F — Ingestion and validation roles | L06 | Ingestion & Validation |
| G — Execution and AI continuity | L07 | AI Execution & Continuity |
| H — Provider integration and portability | L08 | Integration & Portability |
| Security and backup concerns across the roadmap | L09 | Security, Backup & Governance |
| I — User interface and operations | L10 | Mobile Interface & Operations |
| K — Release and evolution, plus cross-cutting verification | L11 | Verification & Release |

The lane screens expose their own tasks, inputs, outputs, dependencies, blockers, evidence, and validation. The Overview screen aggregates these states. Shared Network, Decisions, Evidence & Audit, and Checkpoints & Handoffs provide cross-lane views.

Parallel execution is allowed whenever prerequisites are satisfied. Hard dependencies remain explicit. No lane is required to wait for unrelated lanes, and no lane may override the authoritative status of a shared dependency.

