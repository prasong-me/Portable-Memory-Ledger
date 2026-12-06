# PML Parallel Workbench & Screen Plan

> Status: Proposed interaction and execution model. No UI has been implemented by this document.
> Parent plan: [ROADMAP.md](./ROADMAP.md)
> Branch: planning/master-roadmap

## 1. Purpose

Define how PML work is organized and presented as parallel work lanes with clearly separated screens. The user must be able to see several independent lines of work at once, open each line in its own workspace, and understand how their outputs connect to the shared PML system.

The interface must not turn parallel work into one giant linear task list. It must expose dependencies without forcing unrelated work to wait.

## 2. Navigation model

Use one persistent application shell with three navigation levels:

1. **Overview** — portfolio-level status across all lanes.
2. **Work lanes** — dedicated screens, one per workstream.
3. **Shared network** — cross-lane relationships, decisions, evidence, and system-wide history.

Proposed primary navigation:

- Overview
- Lanes
  - L01 Requirements & Lifecycle
  - L02 Identity & Data Contracts
  - L03 Storage & Infrastructure
  - L04 Event, State & Recovery Engine
  - L05 Knowledge & Relationship Network
  - L06 Ingestion & Validation
  - L07 AI Execution & Continuity
  - L08 Integration & Portability
  - L09 Security, Backup & Governance
  - L10 Mobile Interface & Operations
  - L11 Verification & Release
- Shared Network
- Decisions
- Evidence & Audit
- Checkpoints & Handoffs

The navigation is a view of work, not a separate database per screen. All lanes reference shared canonical records and IDs.

## 3. Screen 0 — Overview / Parallel Control Room

### Purpose
Show the whole system at a glance and let the owner identify where work is progressing, blocked, waiting for a decision, or ready for review.

### Layout
- Header: project identity, environment, current plan version, global health.
- Summary strip: active lanes, blocked lanes, pending owner decisions, failed checks, unverified items.
- Main area: parallel lane board with one card per lane.
- Dependency panel: upstream/downstream relationships for the selected lane.
- Activity stream: latest decisions, evidence captured, status changes, and execution events.
- Owner approval queue: only actions that need human authorization.

### Lane card fields
- Lane ID and title.
- Objective and scope.
- Current state: Not Started / Ready / Active / Blocked / Review / Accepted / Deferred.
- Progress based on accepted deliverables, not arbitrary percentage.
- Current focus and next authorized action.
- Blockers and dependencies.
- Latest evidence and update time.
- Owner decision required: yes/no.

### Interactions
- Open a lane.
- Filter by state, dependency, risk, or owner decision.
- Show all lanes that depend on a selected deliverable.
- Compare lane state at a prior checkpoint.
- Never auto-close a lane because another lane became active.

## 4. Standard layout for every lane screen

Every lane uses the same frame so the user does not need to relearn the interface:

1. **Lane header:** lane ID, objective, scope, state, owner, plan/version.
2. **Inputs:** upstream records, prerequisites, source evidence, and decisions.
3. **Work area:** tasks and sub-work grouped by topic; parallel tasks may be active together.
4. **Outputs:** deliverables, schemas, code, designs, reports, or verified results.
5. **Dependencies:** upstream requirements and downstream consumers.
6. **Risks / blockers:** explicit issue, impact, evidence, and resolution proposal.
7. **Validation:** acceptance criteria, test results, reviewer, and evidence links.
8. **History:** lane events, route revisions, decisions, and checkpoints.
9. **Handoff:** current context, completed work, open items, and next authorized action.

A lane must show its own local state and also the state of its shared dependencies. A local screen must not imply that a shared component is complete if its authoritative record says otherwise.

## 5. Work lane definitions

### L01 — Requirements & Lifecycle

**Objective:** establish the complete system requirements and preserve the fixed lifecycle contract.

**Screen sections:**
- Requirements catalogue.
- Fixed lifecycle 0–7 definition and transition map.
- Non-functional requirements and constraints.
- Terminology and glossary.
- Open questions and owner decisions.
- Requirement-to-test traceability.

**Inputs:** prior discussions, current roadmap, owner instructions, existing project artifacts.

**Outputs:** approved requirements baseline, lifecycle specification, glossary, acceptance criteria.

**Primary dependencies:** none for discovery; its approved contracts inform all other lanes.

**Parallel work inside this lane:** requirement collection, glossary reconciliation, constraint review, and lifecycle-spec recovery can proceed together.

**Gate:** owner confirms the requirements baseline and exact 0–7 lifecycle.

### L02 — Identity & Data Contracts

**Objective:** define the global identity model and canonical record contracts.

**Screen sections:**
- ID policy comparison and decision.
- Entity/record type catalogue.
- Metadata envelope.
- Provenance and lineage contract.
- Relationship types.
- Schema registry and version policy.
- Compatibility and migration tests.

**Inputs:** L01 requirements, traceability requirements, candidate data categories.

**Outputs:** approved ID specification, schema catalogue, relationship contract, example records, validation cases.

**Primary dependencies:** L01 for final approval; draft design can run in parallel with L01 discovery.

**Gate:** IDs and schemas pass uniqueness, provenance, and cross-project traceability review.

### L03 — Storage & Infrastructure

**Objective:** choose and prepare the cloud storage foundation under the free-first and mobile-only constraints.

**Screen sections:**
- Provider/account inventory.
- Region and quota verification.
- Cost boundary.
- Relational database options.
- Object storage options.
- Access and network boundary.
- Environment separation.
- Provisioning approval.

**Inputs:** L01 constraints, L02 draft data contracts, verified provider account data.

**Outputs:** provider decision record, storage topology, cost/permission evidence, approved provisioning plan.

**Primary dependencies:** can research providers in parallel; provisioning waits for approved architecture, account verification, and explicit owner approval.

**Gate:** selected design meets cost, region, security, and portability constraints. No resource is created before approval.

### L04 — Event, State & Recovery Engine

**Objective:** define and later implement append-only history, projections, checkpoints, and recovery behavior.

**Screen sections:**
- Event catalogue.
- Event schema/version.
- Idempotency and concurrency.
- Projection/current-state model.
- Replay and rebuild.
- Checkpoint and snapshot.
- Rollback/compensation.
- Recovery tests.

**Inputs:** L02 identity/event contracts; L03 storage interface.

**Outputs:** event contract, state projection specification, replay/checkpoint design, test suite.

**Primary dependencies:** event and ID contracts; detailed design can begin with draft contracts before storage is provisioned.

**Gate:** event replay reconstructs expected state; duplicate and conflicting writes are safely handled.

### L05 — Knowledge & Relationship Network

**Objective:** connect knowledge, projects, tasks, evidence, events, decisions, and outcomes in one traceable network.

**Screen sections:**
- Entity/node catalogue.
- Relationship/edge catalogue.
- Graph traversal and lineage.
- Knowledge record lifecycle.
- Metadata catalog.
- Search and retrieval strategy.
- Optional semantic/vector index.

**Inputs:** L02 IDs and relationship contracts; L04 event references; L01 knowledge requirements.

**Outputs:** graph model, metadata catalog model, traceability queries, retrieval requirements.

**Primary dependencies:** L02 canonical IDs and schemas; can design in parallel with L03/L04.

**Gate:** traverse from source to derived knowledge/decision/outcome and back to origin with provenance intact.

### L06 — Ingestion & Validation

**Objective:** capture source information, analyze it, and write validated records through the controlled data writer.

**Screen sections:**
- Source intake queue.
- Raw artifact registry.
- Aili analysis workspace.
- Database/Data Writer validation queue.
- Sec completeness/control review.
- Evidence and confidence status.
- Rejected / needs clarification queue.

**Inputs:** user input, files, external research, tool outputs, L02 schemas, L05 relationship model.

**Outputs:** immutable raw source references, normalized record proposals, validated canonical records, validation events.

**Primary dependencies:** draft L02 schemas for prototypes; canonical persistence depends on L03/L04 foundation.

**Gate:** every accepted normalized record links to raw evidence and passes schema, ID, provenance, and completeness checks.

### L07 — AI Execution & Continuity

**Objective:** let AI choose task-specific routes while the controller owns authoritative execution state and acceptance.

**Screen sections:**
- Objective/task intake.
- Context bundle and referenced records.
- AI proposed route.
- Controller active route and revision history.
- Tool permissions and approval gates.
- Execution timeline.
- Checkpoints and resume.
- Acceptance criteria and verified outcome.

**Inputs:** L01 objective and lifecycle rules; L02 task/route contracts; L04 event state; L05 context retrieval; provider/tool capabilities.

**Outputs:** execution instances, route proposals/revisions, tool evidence, checkpoints, handoffs, controller acceptance result.

**Primary dependencies:** route/state contracts; detailed UI and route proposal design can proceed before controller implementation.

**Gate:** an interrupted execution resumes from persisted state; only the controller evaluates PASS / FAIL / PENDING-UNVERIFIABLE against criteria.

### L08 — Integration & Portability

**Objective:** connect providers and ensure PML data can be exported, imported, and moved without losing identity or meaning.

**Screen sections:**
- Provider adapter catalogue.
- Unified access API.
- Pipeline/integration map.
- Provider capability matrix.
- Export package builder.
- Import validation.
- Cross-provider compatibility.
- Connector permission status.

**Inputs:** L02 contracts, L03 provider choices, L04 events, L05 relationships/catalog.

**Outputs:** adapter specifications, API contracts, package format, import/export tests.

**Primary dependencies:** stable canonical contracts; provider discovery can run in parallel.

**Gate:** export/import round trip preserves IDs, relationships, provenance, event continuity, and schema versions.

### L09 — Security, Backup & Governance

**Objective:** protect the system and prove recoverability without hidden cost or permission escalation.

**Screen sections:**
- Identity and permission matrix.
- Secrets and credential policy.
- Data classification and retention.
- Approval policy.
- Audit coverage.
- Backup schedule and destination.
- Integrity checks.
- Restore drill and recovery objectives.
- Cost and quota guardrails.

**Inputs:** all lane designs, provider account evidence, owner risk/cost decisions.

**Outputs:** security model, permission matrix, backup design, recovery procedures, audit requirements.

**Primary dependencies:** initial policy design can run immediately; final backup implementation depends on storage topology and independent destination approval.

**Gate:** permissions are least-privilege, cost boundaries are enforced, and an independent restore test passes.

### L10 — Mobile Interface & Operations

**Objective:** give the owner clear mobile-first control over all lanes and system operations.

**Screen sections:**
- Navigation and screen map.
- Overview dashboard.
- Lane workspaces.
- Shared network explorer.
- Decisions and approvals.
- Evidence/audit viewer.
- Checkpoints and handoffs.
- Connectivity and failure states.
- Accessibility and small-screen behavior.

**Inputs:** lane information architecture, L01 user requirements, API contracts as they mature.

**Outputs:** wireframes, interaction specification, mobile UI, operational views.

**Primary dependencies:** screen planning can proceed in parallel with all lanes; functional implementation depends on stable APIs and permissions.

**Gate:** owner can inspect status, open any lane, approve gated actions, and resume work from a phone.

### L11 — Verification & Release

**Objective:** independently verify system behavior and control release readiness.

**Screen sections:**
- Acceptance criteria catalogue.
- Test matrix by lane.
- Cross-lane integration tests.
- Regression status.
- Security and permission tests.
- Portability and restore evidence.
- Release checklist.
- Known limitations and sign-off.

**Inputs:** deliverables and evidence from every lane.

**Outputs:** test reports, defect records, release decision, verified handoff package.

**Primary dependencies:** test design begins with L01/L02; final end-to-end acceptance depends on integrated implementations.

**Gate:** all critical acceptance criteria are evidenced; unresolved limitations are explicitly accepted by the owner or release is blocked.

## 6. Parallel execution model

Work is planned as a dependency graph, not a single sequence.

### Can start in parallel immediately
- L01 requirements/lifecycle recovery.
- L02 draft ID/schema design.
- L03 provider/account/quota research (read-only).
- L05 draft graph and knowledge model.
- L09 threat model, permission principles, and backup requirements.
- L10 mobile screen map and wireframes.
- L11 acceptance/test strategy.

### Can proceed with draft contracts
- L04 event and state design can start using versioned draft contracts.
- L06 ingestion UX and validation rules can be designed before live persistence exists.
- L07 route/controller interaction and execution state model can be designed before tools are wired.
- L08 adapter capability research and export format design can proceed before provider selection.

### Must wait for explicit prerequisites
- Production canonical writes wait for approved schemas and storage/write boundary.
- Provider provisioning waits for cost/region/permission verification and owner approval.
- Live tool execution waits for permission policy and controller boundaries.
- Backup automation waits for an independent destination and restore procedure.
- Release acceptance waits for cross-lane integration evidence.

## 7. Cross-lane handoff contract

Every deliverable passed from one lane to another must include:

- deliverable ID and version;
- producing lane and producing task;
- input record IDs;
- output artifact or canonical record references;
- schema/version;
- evidence and validation status;
- assumptions and known limitations;
- downstream lanes that consume it;
- acceptance criteria and reviewer;
- event/history reference.

A receiving lane may mark an input as accepted, rejected, or needs clarification. It must not silently alter the producing lane's source artifact.

## 8. Shared status model

Use the same state vocabulary across overview and lane screens:

- **Not Started** — no active work has begun.
- **Ready** — prerequisites are satisfied and work may begin.
- **Active** — work is in progress.
- **Blocked** — a concrete dependency or issue prevents progress.
- **Waiting for Owner** — a decision or authorization is required.
- **Review** — deliverable awaits validation.
- **Accepted** — acceptance criteria passed with recorded evidence.
- **Deferred** — intentionally postponed by an explicit decision.
- **Failed** — acceptance criteria were not met; defect and evidence are recorded.

Do not use a single percentage as the source of truth. If a visual progress indicator is used, calculate it from accepted deliverables and show its definition.

## 9. Cross-lane relationship and visibility rules

- Every lane has a stable lane ID.
- Tasks and deliverables have global PML IDs, not just lane-local numbers.
- A lane can consume deliverables from several lanes.
- A deliverable can be reused by multiple lanes without duplicating its canonical source.
- Dependencies must distinguish hard blockers from informational relationships.
- Changes to a shared contract notify affected lanes through recorded events.
- A lane's local completion cannot override the global status of a shared dependency.
- All screens are projections over the same canonical data network.

## 10. Suggested mobile navigation and screen behavior

On a phone:
- Keep a compact bottom navigation for Overview, Lanes, Network, and Activity.
- Put the lane selector inside the Lanes section; each lane opens a dedicated full-screen workspace.
- Use collapsible sections for Inputs, Work, Outputs, Dependencies, Validation, and History.
- Keep blockers and owner approvals visible without scrolling through the full work history.
- Provide a global search that returns records with their IDs and source links.
- Provide a persistent “current context” indicator so the owner can see which lane/task is being viewed without implying other lanes have stopped.

On larger screens, the same information architecture may expand into a multi-column workspace, but no function may require a desktop-only workflow.

## 11. First planning cycle and immediate work allocation

The first planning cycle should populate each lane with:
- known requirements and evidence;
- open questions;
- candidate deliverables;
- upstream/downstream dependencies;
- proposed acceptance criteria;
- status and next authorized action.

Initial parallel assignments:
- L01: recover and validate the fixed lifecycle 0–7 and consolidate requirements.
- L02: draft the global ID and metadata/schema proposal.
- L03: verify current connected-provider capabilities, account limits, regions, and free-tier cost boundaries without provisioning.
- L05: draft node/edge and lineage concepts using the ID proposal as a dependency.
- L09: draft permission, cost, privacy, and independent-backup requirements.
- L10: define mobile screen wireframes and navigation.
- L11: map acceptance tests to the requirements.
- L04, L06, L07, and L08: produce draft contracts and interface designs that can be reviewed in parallel, while marking dependencies on approved IDs, storage, and controller contracts.

This is a planning allocation, not authorization to create cloud resources, deploy code, or write production data.

## 12. Decisions still needed from the owner

1. Confirm whether these 11 lanes are the right separation or whether any should be merged/split.
2. Confirm the lane names and labels, especially the roles and wording used for Aili and Sec.
3. Confirm whether the overview should default to a board view, dependency map, or split view on mobile.
4. Confirm the exact fixed lifecycle 0–7 specification before mapping it into lane tasks.
5. Confirm whether L11 Verification should remain a separate lane or be represented as a shared function across all lanes. The recommendation is a separate lane plus local validation panels in every lane.

## 13. Governance

- This file defines the proposed parallel workbench and screen model; it does not implement the UI.
- Keep lane boundaries stable unless the owner approves a change.
- Work can proceed in parallel where dependencies allow.
- Do not create duplicate data stores for each lane.
- Do not silently mark a lane complete or close its unfinished work.
- Record decisions and dependency changes with evidence.
- Keep planned, active, blocked, accepted, and unverified work visibly distinct.
